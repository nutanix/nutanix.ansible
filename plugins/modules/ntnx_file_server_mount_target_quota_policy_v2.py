#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_mount_target_quota_policy_v2
short_description: Create, Update, Delete quota policies on a Nutanix Files mount target
version_added: "2.7.0"
description:
    - Create, Update, Delete a quota policy on a mount target of a file server in Nutanix Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Quota Policy) -
      Required Roles: File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Update a Quota Policy) -
      Required Roles: File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - >-
      B(Delete a Quota Policy) -
      Required Roles: File Server Share Admin, Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be to create a quota policy.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be to update the quota policy.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be to delete the quota policy.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external ID of the quota policy.
            - Required for update and delete operations.
        type: str
    file_server_ext_id:
        description:
            - The external ID of the file server.
        type: str
        required: true
    mount_target_ext_id:
        description:
            - The external ID of the mount target.
        type: str
        required: true
    principal_type:
        description:
            - Principal type.
        type: str
        choices:
            - USER
            - GROUP
    principal_name:
        description:
            - Principal name is the name of the user or group, assigned to the principal type.
        type: str
    size_in_bytes:
        description:
            - Quota size in bytes.
            - Required for create operation.
        type: int
    enforcement_type:
        description:
            - Enforcement type of quota.
        type: str
        choices:
            - SOFT
            - HARD
    notification_recipients:
        description:
            - List of recipient's emails.
        type: list
        elements: str
    is_notification_enabled:
        description:
            - Enables email notifications.
            - Email notifications will be sent if the user or group is close to the quota provided or quota is reached if it's
              user level quota, or if usage of directories is close to the quota provided or quota is reached in case of
              directory level quota.
        type: bool
    type:
        description:
            - Type of quota policy.
        type: str
        choices:
            - USER_LEVEL
            - DIRECTORY_LEVEL
    directories:
        description:
            - List of directories within one directory level quota policy.
            - If only one directory is specified, that directory will have a specified limit.
            - If multiple directories specified, than all directories will share a single limit/quota (they all collectively
              can use C(size_in_bytes) space).
        type: list
        elements: str
    is_ad_user_notification_enabled:
        description:
            - Enables email notifications for the user or group specified in the principal type.
            - An email notification to users will be sent if the user is close to the quota provided or quota is reached and
              only to AD users who have the email addresses configured in their profile.
            - If user notifications are disabled, email notifications will be sent only to additional email recipients list,
              if specified.
            - The field is needed for User level quotas only.
        type: bool
    is_alert_notification_enabled:
        description:
            - Enables alert notifications.
            - An alert will be raised if the usage is close to the quota provided or quota is reached.
        type: bool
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
- name: Create a user level quota policy on a mount target
  nutanix.ncp.ntnx_file_server_mount_target_quota_policy_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    mount_target_ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    type: USER_LEVEL
    principal_type: USER
    principal_name: "domain\\user1"
    size_in_bytes: 1073741824
    enforcement_type: SOFT
    is_notification_enabled: true
    is_ad_user_notification_enabled: false
    is_alert_notification_enabled: true
    notification_recipients:
      - john.doe@example.com
  register: result
  ignore_errors: true

- name: Update a quota policy
  nutanix.ncp.ntnx_file_server_mount_target_quota_policy_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "48f78959-14a6-4c47-b5db-920460c4b668"
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    mount_target_ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    type: USER_LEVEL
    principal_type: USER
    principal_name: "domain\\user1"
    size_in_bytes: 2147483648
    enforcement_type: HARD
    is_notification_enabled: true
    is_ad_user_notification_enabled: true
    is_alert_notification_enabled: true
    notification_recipients:
      - john.doe@example.com
      - jane.doe@example.com
  register: result
  ignore_errors: true

- name: Delete a quota policy
  nutanix.ncp.ntnx_file_server_mount_target_quota_policy_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "48f78959-14a6-4c47-b5db-920460c4b668"
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    mount_target_ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting a quota policy.
    - If C(wait) is true and the operation is Create or Update, it will contain the quota policy details.
    - If C(wait) is false or the operation is Delete, it will contain the task details.
  returned: always
  type: dict
  sample:
    {
      "directories": null,
      "enforcement_type": "SOFT",
      "ext_id": "48f78959-14a6-4c47-b5db-920460c4b668",
      "is_ad_user_notification_enabled": false,
      "is_alert_notification_enabled": true,
      "is_notification_enabled": true,
      "links": null,
      "mount_target_ext_id": "9c1e537d-6777-4c22-5d41-ddd0c3337aa9",
      "notification_recipients": ["john.doe@example.com"],
      "principal_name": "domain\\user1",
      "principal_type": "USER",
      "size_in_bytes": 1073741824,
      "tenant_id": null,
      "type": "USER_LEVEL",
      "used_space_bytes": 0
    }

task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
  description:
    - The external ID of the quota policy.
  returned: always
  type: str
  sample: "48f78959-14a6-4c47-b5db-920460c4b668"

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
  sample: "Api Exception raised while creating quota policy"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_quota_policies_api_instance,
)
from ..module_utils.v4.files.helpers import get_quota_policy  # noqa: E402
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
        mount_target_ext_id=dict(type="str", required=True),
        principal_type=dict(
            type="str",
            choices=["USER", "GROUP"],
            obj=files_sdk.PrincipalType,
        ),
        principal_name=dict(type="str"),
        size_in_bytes=dict(type="int"),
        enforcement_type=dict(
            type="str",
            choices=["SOFT", "HARD"],
            obj=files_sdk.EnforcementType,
        ),
        notification_recipients=dict(type="list", elements="str"),
        is_notification_enabled=dict(type="bool"),
        type=dict(
            type="str",
            choices=["USER_LEVEL", "DIRECTORY_LEVEL"],
            obj=files_sdk.QuotaPolicyType,
        ),
        directories=dict(type="list", elements="str"),
        is_ad_user_notification_enabled=dict(type="bool"),
        is_alert_notification_enabled=dict(type="bool"),
    )
    return module_args


def create_quota_policy(module, result, api_instance):
    validate_required_params(module, ["size_in_bytes", "enforcement_type"])
    file_server_ext_id = module.params.get("file_server_ext_id")
    mount_target_ext_id = module.params.get("mount_target_ext_id")

    sg = SpecGenerator(module)
    default_spec = files_sdk.QuotaPolicy()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create quota policy spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_quota_policy(
            fileServerExtId=file_server_ext_id,
            mountTargetExtId=mount_target_ext_id,
            body=spec,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating quota policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(task_status)
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_quota_policy(
                module, api_instance, ext_id, file_server_ext_id, mount_target_ext_id
            )
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for quota policy"
                ),
                msg="Failed to get entity ext_id from task for quota policy",
            )
    result["changed"] = True


def check_quota_policy_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_quota_policy(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    file_server_ext_id = module.params.get("file_server_ext_id")
    mount_target_ext_id = module.params.get("mount_target_ext_id")

    current_spec = get_quota_policy(
        module, api_instance, ext_id, file_server_ext_id, mount_target_ext_id
    )

    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update quota policy spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_quota_policy_idempotency(current_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating quota policy", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.update_quota_policy_by_id(
            fileServerExtId=file_server_ext_id,
            mountTargetExtId=mount_target_ext_id,
            extId=ext_id,
            body=update_spec,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating quota policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_quota_policy(
            module, api_instance, ext_id, file_server_ext_id, mount_target_ext_id
        )
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_quota_policy(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    file_server_ext_id = module.params.get("file_server_ext_id")
    mount_target_ext_id = module.params.get("mount_target_ext_id")

    if module.check_mode:
        result["msg"] = "Quota policy with ext_id:{0} will be deleted.".format(ext_id)
        return

    current_spec = get_quota_policy(
        module, api_instance, ext_id, file_server_ext_id, mount_target_ext_id
    )
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting quota policy", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_quota_policy_by_id(
            fileServerExtId=file_server_ext_id,
            mountTargetExtId=mount_target_ext_id,
            extId=ext_id,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting quota policy",
        )
    if resp:
        task_ext_id = resp.data.ext_id
        result["task_ext_id"] = task_ext_id
        if task_ext_id and module.params.get("wait"):
            resp = wait_for_completion(module, task_ext_id, True)
            result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("size_in_bytes", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_quota_policies_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_quota_policy(module, result, api_instance)
        else:
            create_quota_policy(module, result, api_instance)
    else:
        delete_quota_policy(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
