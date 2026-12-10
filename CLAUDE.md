# <product name>

A Loom product repo, created from `tunnel49/loom-template`. Issues labelled `loom:queued` are
built by Loom's agents; how the factory works: https://github.com/tunnel49/loom

## Stack
Python 3.12, stdlib only unless an issue says otherwise. Code in `app/`, tests in `tests/`.
Run the tests with `pip install pytest && pytest -q`; that is what `ci` runs.

## Rules for agents
- Every change comes with tests, and `pytest -q` must pass before you push.
- PRs follow Loom's conventions (title, description headings, linked issue): the `pr-title`
  check enforces them.
- This repo is public, Actions logs included: never add secrets, `.env` files or private data.

<!-- Replace this section with what the product is, its layout and its conventions. -->
