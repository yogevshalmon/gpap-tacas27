"""The artifact image, checked without Docker: what it pins, installs and copies agrees with the
files it has to agree with. Building and running it is eval/artifact/check_image.sh's job.

  * the artifact layer installs the compared samplers' dependencies as rivals_setup.sh does;
  * the entry point accepts exactly reproduce.sh's steps;
  * the image's scripts parse.
"""
import pathlib
import re
import shlex
import subprocess

import pytest

from tests.conftest import REPO_ROOT

REPO = pathlib.Path(REPO_ROOT)
ARTIFACT = REPO / "eval" / "artifact"


def test_the_image_installs_the_compared_samplers_deps_as_rivals_setup_does():
    """`setup` runs rivals_setup.sh, which pip-installs the compared samplers' dependencies. The
    image installs the same requirements, so in a container that line is satisfied and needs no
    network. Drift would surface only in the offline gate, much later."""
    setup = (REPO / "eval" / "rivals" / "rivals_setup.sh").read_text()
    m = re.search(r"-m pip install -q (.+?)\s*\\$", setup, re.M)
    assert m, "rivals_setup.sh no longer has its pip line"
    want = shlex.split(m.group(1))
    docker = (ARTIFACT / "Dockerfile").read_text()
    have = [shlex.split(g) for g in re.findall(r"pip install (.+?)\s*(?:\\|&&|$)", docker, re.M)]
    assert want in have, f"the image does not install {want}; it installs {have}"


def test_the_entrypoint_takes_exactly_reproduce_sh_steps():
    """The entry point runs a step through reproduce.sh and anything else as a command, so a step
    reproduce.sh gains would otherwise be run as a command that does not exist."""
    reproduce = (ARTIFACT / "reproduce.sh").read_text()
    dispatch = reproduce[reproduce.rindex('case "$STEP" in'):]
    steps = set(re.findall(r"^\s+(\w+)\)\s+step_\w+", dispatch, re.M))
    entry = (ARTIFACT / "docker_entrypoint.sh").read_text()
    accepted = re.search(r"^\s+((?:\w+\|)+\w+)\)", entry, re.M)
    assert steps and accepted and set(accepted.group(1).split("|")) == steps


@pytest.mark.parametrize("name", ["docker_entrypoint.sh", "make_image.sh", "check_image.sh"])
def test_the_image_scripts_parse(name):
    """`bash -n`: a syntax error in these shows only when someone builds or starts an image."""
    r = subprocess.run(["bash", "-n", str(ARTIFACT / name)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
