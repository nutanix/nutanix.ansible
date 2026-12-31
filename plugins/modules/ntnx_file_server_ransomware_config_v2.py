#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_ransomware_config_v2
short_description: Create, Update, Delete ransomware configuration of a file server in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create, Update, Delete ransomware configuration for a file server in Nutanix Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create ransomware configuration) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Update ransomware configuration) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Delete ransomware configuration) -
      Required Roles: File Server Security Admin, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create ransomware configuration.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update ransomware configuration.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete ransomware configuration.
        type: str
        required: false
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external identifier of the ransomware config of the file server.
            - Required for updating or deleting the ransomware configuration.
        type: str
        required: false
    file_server_ext_id:
        description:
            - The external identifier of the file server.
        type: str
        required: true
    file_extensions:
        description:
            - Ransomware file patterns. Ex - *.txt, ?.db.
        type: list
        elements: str
        required: false
    excluded_mount_target_ext_ids:
        description:
            - List of mount targets to be excluded from ransomware configuration.
        type: list
        elements: str
        required: false
    wait:
        description:
            - Wait for the task to complete.
        type: bool
        required: false
        default: true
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
- name: Create ransomware configuration for a file server
  nutanix.ncp.ntnx_file_server_ransomware_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    file_extensions:
      - "*.txt"
      - "?.db"
    excluded_mount_target_ext_ids:
      - "e227f6af-136c-4d08-8d27-f263c8a92c81"
  register: result

- name: Update ransomware configuration for a file server
  nutanix.ncp.ntnx_file_server_ransomware_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    ext_id: "6c183559-3228-4741-a373-0efbc0daa547"
    file_extensions:
      - "*.txt"
      - "*.locked"
    excluded_mount_target_ext_ids:
      - "e227f6af-136c-4d08-8d27-f263c8a92c81"
  register: result

- name: Delete ransomware configuration for a file server
  nutanix.ncp.ntnx_file_server_ransomware_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    ext_id: "6c183559-3228-4741-a373-0efbc0daa547"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting ransomware configuration.
        - If C(wait) is true and the operation is Create or Update, it will contain the ransomware configuration details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "excluded_mount_target_ext_ids": null,
            "ext_id": "6c183559-3228-4741-a373-0efbc0daa547",
            "file_extensions": [
                "*.txt",
                "?.db"
            ],
            "links": null,
            "tenant_id": null
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
ext_id:
    description:
        - The external ID of the ransomware configuration.
    returned: always
    type: str
    sample: "6c183559-3228-4741-a373-0efbc0daa547"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
skipped:
    description: This indicates whether the task was skipped
    returned: when module is idempotent
    type: bool
    sample: false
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
    returned: When there is an error, module is idempotent or check mode (in delete operation)
    type: str
    sample: "Api Exception raised while creating ransomware config"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_ransomware_configs_api_instance,
)
from ..module_utils.v4.files.helpers import get_ransomware_config  # noqa: E402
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
        ext_id=dict(type="str"),
        file_server_ext_id=dict(type="str", required=True),
        file_extensions=dict(type="list", elements="str"),
        excluded_mount_target_ext_ids=dict(type="list", elements="str"),
    )
    return module_args


def create_ransomware_config(module, result, api_instance):
    file_server_ext_id = module.params.get("file_server_ext_id")
    sg = SpecGenerator(module)
    default_spec = files_sdk.RansomwareConfig()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create ransomware config spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_ransomware_config(
            fileServerExtId=file_server_ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating ransomware config",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(
            task_status, rel=TASK_CONSTANTS.RelEntityType.RANSOMWARE_CONFIG
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_ransomware_config(
                module, api_instance, ext_id, file_server_ext_id
            )
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for ransomware config"
                ),
                msg="Failed to get entity ext_id from task for ransomware config",
            )
    result["changed"] = True


def check_ransomware_config_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_ransomware_config(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id
    old_spec = get_ransomware_config(module, api_instance, ext_id, file_server_ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating ransomware config", **result
        )
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update ransomware config spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_ransomware_config_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.update_ransomware_config_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating ransomware config",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_ransomware_config(module, api_instance, ext_id, file_server_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_ransomware_config(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Ransomware config with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    old_spec = get_ransomware_config(module, api_instance, ext_id, file_server_ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting ransomware config", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_ransomware_config_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting ransomware config",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id, True)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("file_extensions", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_ransomware_configs_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_ransomware_config(module, result, api_instance)
        else:
            validate_required_params(module, ["file_server_ext_id"])
            create_ransomware_config(module, result, api_instance)
    else:
        delete_ransomware_config(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
