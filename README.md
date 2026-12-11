running the server inside of blender will just stall and lock the UI so we need to put that server into a thread

The problem with just putting that into a thread is as we continue to devlop that code we need to shut down the previous instance to start a new one

To have persistent scope between executions we need to register an addon and unregister an addon to start a new one

We were last working on the blender manifest toml and the init.py and referencing the blender addon manual https://developer.blender.org/docs/handbook/extensions/addon_dev_setup/#setting-up-project

Here is the link for the documentation that showed the basic addon structure:
https://docs.blender.org/manual/en/latest/advanced/scripting/addon_tutorial.html