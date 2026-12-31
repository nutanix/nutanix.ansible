#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_mount_target_worm_legal_hold_v2
short_description: Enable or disable WORM legal hold on a Nutanix file server mount target
version_added: "2.7.0"
description:
    - Enable or disable the WORM (Write Once Read Many) legal hold on a mount target of a Nutanix file server.
    - If C(state) is C(present), the WORM legal hold is enabled on the mount target.
    - If C(state) is C(absent), the WORM legal hold is disabled on the mount target.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Enable WORM legal hold) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Disable WORM legal hold) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is set to C(present), the WORM legal hold is enabled on the mount target.
            - If C(state) is set to C(absent), the WORM legal hold is disabled on the mount target.
        type: str
        choices:
            - present
            - absent
        default: present
    file_server_ext_id:
        description:
            - The external ID of the file server that owns the mount target.
        type: str
        required: true
    ext_id:
        description:
            - The external ID of the mount target.
        type: str
        required: true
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
- name: Enable WORM legal hold on a mount target
  nutanix.ncp.ntnx_mount_target_worm_legal_hold_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
  register: result

- name: Disable WORM legal hold on a mount target
  nutanix.ncp.ntnx_mount_target_worm_legal_hold_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    file_server_ext_id: "e1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for enabling or disabling WORM legal hold on a mount target.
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
        - The external ID of the mount target.
    returned: always
    type: str
    sample: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
failed:
    description: This indicates whether the task failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error or in check mode operation
    type: str
    sample: "WORM legal hold will be enabled on mount target with ext_id:9c1e537d-6777-4c22-5d41-ddd0c3337aa9."
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_mount_targets_api_instance,
)
from ..module_utils.v4.files.helpers import get_mount_target  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present", "absent"]),
        file_server_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str", required=True),
    )
    return module_args


def _get_if_match(module, result, api_instance, file_server_ext_id, ext_id):
    current_spec = get_mount_target(module, api_instance, file_server_ext_id, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        module.fail_json(
            "Unable to fetch etag for updating WORM legal hold on mount target",
            **result,
        )
    return etag


def enable_worm_legal_hold(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = (
            "WORM legal hold will be enabled on mount target with "
            "ext_id:{0}.".format(ext_id)
        )
        return

    etag = _get_if_match(module, result, api_instance, file_server_ext_id, ext_id)
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.enable_worm_legal_hold(
            fileServerExtId=file_server_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while enabling WORM legal hold on mount target",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def disable_worm_legal_hold(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = (
            "WORM legal hold will be disabled on mount target with "
            "ext_id:{0}.".format(ext_id)
        )
        return

    etag = _get_if_match(module, result, api_instance, file_server_ext_id, ext_id)
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.disable_worm_legal_hold(
            fileServerExtId=file_server_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while disabling WORM legal hold on mount target",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_mount_targets_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        enable_worm_legal_hold(module, result, api_instance)
    else:
        disable_worm_legal_hold(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
