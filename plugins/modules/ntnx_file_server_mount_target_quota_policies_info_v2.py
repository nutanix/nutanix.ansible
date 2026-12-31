#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_mount_target_quota_policies_info_v2
short_description: Fetch quota policies info for a Nutanix Files file server
version_added: "2.7.0"
description:
    - This module allows you to fetch information about quota policies in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific quota policy (C(mount_target_ext_id) is required).
    - If C(ext_id) is not provided and C(mount_target_ext_id) is provided, list quota policies for that mount target.
    - If neither C(ext_id) nor C(mount_target_ext_id) is provided, list quota policies for all shares of the file server.
    - Multiple quota policies can be optionally filtered, paginated or fetched using fetch_all.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get a Quota Policy by ext_id) -
      Required Roles: File Server Share Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List quota policies for a mount target) -
      Required Roles: File Server Share Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List quota policies for all shares) -
      Required Roles: File Server Share Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    ext_id:
        description:
            - The external ID of the quota policy.
            - When provided, C(mount_target_ext_id) is also required to fetch the specific quota policy.
        type: str
    file_server_ext_id:
        description:
            - The external ID of the file server.
        type: str
        required: true
    mount_target_ext_id:
        description:
            - The external ID of the mount target.
            - Required when C(ext_id) is provided.
            - When provided without C(ext_id), quota policies of that mount target are listed.
        type: str
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_info_v2
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Get quota policy using ext_id
  nutanix.ncp.ntnx_file_server_mount_target_quota_policies_info_v2:
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    mount_target_ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    ext_id: "48f78959-14a6-4c47-b5db-920460c4b668"
  register: result
  ignore_errors: true

- name: List all quota policies for a file server
  nutanix.ncp.ntnx_file_server_mount_target_quota_policies_info_v2:
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
  register: result
  ignore_errors: true

- name: List quota policies for a mount target
  nutanix.ncp.ntnx_file_server_mount_target_quota_policies_info_v2:
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    mount_target_ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
  register: result
  ignore_errors: true

- name: List quota policies with filter
  nutanix.ncp.ntnx_file_server_mount_target_quota_policies_info_v2:
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    filter: "principalName eq 'domain\\user1'"
  register: result
  ignore_errors: true

- name: List quota policies with limit
  nutanix.ncp.ntnx_file_server_mount_target_quota_policies_info_v2:
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    limit: 1
  register: result
  ignore_errors: true

- name: List all quota policies with fetch_all
  nutanix.ncp.ntnx_file_server_mount_target_quota_policies_info_v2:
    file_server_ext_id: "6f3f2e89-1d9a-4c1a-9c5c-1b0e5f0e9b28"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix files quota policies info v4 API.
    - The file server is hosted on the FCVM (File Server VM).
    - It can be a single quota policy if external ID is provided.
    - List of multiple quota policies if external ID is not provided with optional filter, limit, or fetch_all.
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

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution
  returned: when an error occurs
  type: str

failed:
  description: This field typically holds information about if the task have failed
  returned: always
  type: bool
  sample: false

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching quota policies info"

ext_id:
  description: External ID of the quota policy
  returned: when external ID is provided
  type: str
  sample: "48f78959-14a6-4c47-b5db-920460c4b668"

total_available_results:
  description: The total number of available quota policies in PC.
  returned: when all quota policies are fetched
  type: int
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_quota_policies_api_instance,
)
from ..module_utils.v4.files.helpers import get_quota_policy  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    list_entities,
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    module_args = dict(
        ext_id=dict(type="str"),
        file_server_ext_id=dict(type="str", required=True),
        mount_target_ext_id=dict(type="str"),
    )

    return module_args


def get_quota_policy_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    validate_required_params(module, ["mount_target_ext_id"])
    file_server_ext_id = module.params.get("file_server_ext_id")
    mount_target_ext_id = module.params.get("mount_target_ext_id")
    resp = get_quota_policy(
        module, api_instance, ext_id, file_server_ext_id, mount_target_ext_id
    )
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_quota_policies(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating quota policies info spec", **result)

    file_server_ext_id = module.params.get("file_server_ext_id")
    mount_target_ext_id = module.params.get("mount_target_ext_id")

    try:
        if mount_target_ext_id:
            resp = list_entities(
                api_instance.list_quota_policies,
                kwargs=kwargs,
                fileServerExtId=file_server_ext_id,
                mountTargetExtId=mount_target_ext_id,
            )
        else:
            resp = list_entities(
                api_instance.list_all_quota_policies,
                kwargs=kwargs,
                fileServerExtId=file_server_ext_id,
            )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching quota policies info",
        )

    resp = strip_internal_attributes(resp.to_dict())
    total_available_results = resp.get("metadata").get("total_available_results")
    result["total_available_results"] = total_available_results
    resp = resp.get("data")

    if not resp:
        resp = []
    result["response"] = resp


def run_module():
    module = BaseInfoModule(
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        mutually_exclusive=[
            ("ext_id", "filter"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_quota_policies_api_instance(module)
    if module.params.get("ext_id"):
        get_quota_policy_using_ext_id(module, api_instance, result)
    else:
        get_quota_policies(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
