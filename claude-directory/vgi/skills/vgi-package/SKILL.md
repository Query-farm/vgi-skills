---
name: vgi-package
description: Prepare a tested VGI worker for a teammate using local project files. Use for source or binary archives, platform and runtime requirements, integrity checks and testing an extracted copy.
---

# Prepare a VGI worker for another developer

Identify the target operating system, architecture, runtime and delivery format. Keep all work inside the workspace. Use only existing tools and local inputs. If the packaging process would contact a service, publish an artifact, retrieve dependencies or change machine settings, stop at a file list and verification plan.

## Choose the contents

For a source distribution, include the required source, dependency locks and runtime instructions. For a binary distribution, identify the platform and any required shared libraries. Preserve the project's license, version, launcher and provenance.

Select the required files explicitly. Exclude private configuration, personal data, caches and links outside the project. Include the engine and SDK versions, a small fictional fixture, the expected output and the SQL needed to attach and query the worker.

## Check the delivered copy

Compare the archive contents with the approved file list. Test the resulting archive with the fictional fixture in a separate clean workspace directory so the original project cannot hide missing files. Confirm that the worker starts from the documented location and that a query returns the expected columns, types and values.

Record the archive name, size and checksum with the test result. If the intended platform is unavailable, state which platform was tested and which still needs a check. If only a packaging plan was possible, list the remaining steps without claiming that an artifact was produced.
