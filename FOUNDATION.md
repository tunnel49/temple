# Foundation

What always holds in our repos.

## Nothing from outside runs in our builds unless it's pinned to its exact content

Otherwise someone else can change what runs there, with our keys within reach.

Exact content means a hash: the full commit of an action, the digest of an image, the checksum of a
download or a package. A tag or a version isn't enough, since other content can be put behind it.
Outside is everything that isn't from the tunnel49 organization.

The hash is in our own repo, and what is fetched is checked against it before anything uses it. That is
enough. Where something can be fetched by its hash, as an image can by its digest, we do that and check
it too, since it is more robust.

The machine that GitHub gives a build is the one exception, since it can't be pinned.

We don't meet this everywhere yet, and no check stops a pull request that breaks it.
[weave#71](https://github.com/tunnel49/weave/issues/71) lists what is missing, and
[weave/ADR-0029](https://github.com/tunnel49/weave/blob/main/docs/decisions/0029-no-npm-and-what-we-fetch/adr.md)
says how we fetch things.
