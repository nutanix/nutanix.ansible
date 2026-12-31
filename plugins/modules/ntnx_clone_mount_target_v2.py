#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_clone_mount_target_v2
short_description: Clone a mount target (share) on a Nutanix file server
version_added: "2.7.0"
description:
    - Clone an existing mount target (share) on a Nutanix file server using Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Clone a Mount Target) -
      Required Roles: CSI System, File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will clone the mount target.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    file_server_ext_id:
        description:
            - The external ID of the file server that owns the mount target.
        type: str
        required: true
    ext_id:
        description:
            - The external ID of the source mount target to clone.
        type: str
        required: true
    name:
        description:
            - Mount target name for the cloned mount target.
        type: str
        required: true
    description:
        description:
            - Mount target description for the cloned mount target.
        type: str
    snapshot_ext_id:
        description:
            - The external ID of the snapshot to clone the mount target from.
        type: str
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_operations_v2
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Clone a mount target
  nutanix.ncp.ntnx_clone_mount_target_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    name: "ansible-share-clone"
    description: "Cloned by Ansible"
  register: result

- name: Clone a mount target from a snapshot
  nutanix.ncp.ntnx_clone_mount_target_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    name: "ansible-share-clone-from-snap"
    snapshot_ext_id: "48f78959-14a6-4c47-b5db-920460c4b668"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for cloning a mount target.
        - If C(wait) is true, it will contain the final task payload after completion.
        - If C(wait) is false, it will contain the initial task details.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
ext_id:
    description:
        - The external ID of the cloned mount target.
    returned: when the mount target is cloned and wait is true
    type: str
    sample: "a4c0a5d2-6e2f-4a52-9d3e-5d7b1f1c8e11"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
error:
    description: This indicates the error message if any error occurred
    returned: When an error occurs
    type: str
failed:
    description: This indicates whether the task failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while cloning mount target"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_mount_targets_api_instance,
)
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_files_py_client as files_sdk  # noqa: E402
except ImportError:
    from ..module_utils.v4.sdk_mock import mock_sdk as files_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        file_server_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str", required=True),
        name=dict(type="str", required=True),
        description=dict(type="str"),
        snapshot_ext_id=dict(type="str"),
    )
    return module_args


def clone_mount_target(module, result, api_instance):
    validate_required_params(module, ["name"])
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    # ext_id / file_server_ext_id are path parameters. ext_id also collides
    # with the read-only MountTargetCloneSpec.ext_id attribute, so exclude both
    # from the request body.
    attr = deepcopy(module.params)
    attr.pop("ext_id", None)
    attr.pop("file_server_ext_id", None)

    sg = SpecGenerator(module)
    default_spec = files_sdk.MountTargetCloneSpec()
    spec, err = sg.generate_spec(obj=default_spec, attr=attr)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating clone mount target spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.clone_mount_target(
            fileServerExtId=file_server_ext_id, extId=ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while cloning mount target",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
        cloned_ext_id = get_entity_ext_id_from_task(task_status)
        if cloned_ext_id:
            result["ext_id"] = cloned_ext_id
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_mount_targets_api_instance(module)
    clone_mount_target(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
