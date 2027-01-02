# Images, containers and layers

**The problem.** Code that works on my PC can fail elsewhere because Python, a library or a setting differs. We want to test one thing and ship that same thing.

**How it works.** An image is a read-only package of an operating system's files, Python, our libraries and our code. A container is a running copy of an image. Each step in a Dockerfile makes a layer. Docker reuses a layer if that step and everything before it are unchanged, so one change rebuilds every layer after it. That is why steps go from rarely changed to often changed.

**How we use it.** `apps/api/Dockerfile` installs libraries first, copies our code second and sets the version last. On 2 January 2027, a one-line code change rebuilt in 2.4 seconds this way and 4.6 seconds with the code copied first. The gap grows as we add libraries. Development tools stay out, and the API runs as a user that cannot change its own files. GitHub Actions builds the image, calls `/health` on it, and publishes that same image.

**At a larger scale.** Images are scanned for known security holes, signed, and kept in a private registry near where they run. The base image is pinned to an exact digest and updated by a bot.

**Official docs.** [Docker build cache](https://docs.docker.com/build/cache/) and [uv in Docker](https://docs.astral.sh/uv/guides/integration/docker/)
