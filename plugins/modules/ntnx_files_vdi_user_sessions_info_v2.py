#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_files_vdi_user_sessions_info_v2
short_description: Fetch Nutanix Files VDI synchronization user sessions info
version_added: "2.7.0"
description:
    - This module allows you to fetch information about VDI synchronization user sessions in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific VDI synchronization user session.
    - If C(ext_id) is not provided, list multiple VDI synchronization user sessions optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get VDI synchronization user session by ext_id) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all the VDI synchronization user sessions) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    file_server_ext_id:
        description:
            - The External ID of the file server.
        type: str
        required: true
    replication_policy_ext_id:
        description:
            - The External ID of the VDI sync replication policy.
        type: str
        required: true
    ext_id:
        description:
            - The External ID of the VDI synchronization user session.
            - If provided, fetch details of the specific VDI synchronization user session.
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
- name: Get VDI user session using ext_id
  nutanix.ncp.ntnx_files_vdi_user_sessions_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    replication_policy_ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
  register: result
  ignore_errors: true

- name: List all VDI user sessions
  nutanix.ncp.ntnx_files_vdi_user_sessions_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    replication_policy_ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
  register: result
  ignore_errors: true

- name: List VDI user sessions with filter
  nutanix.ncp.ntnx_files_vdi_user_sessions_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    replication_policy_ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
    filter: "userName eq 'example-user'"
  register: result
  ignore_errors: true

- name: List VDI user sessions with limit
  nutanix.ncp.ntnx_files_vdi_user_sessions_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    replication_policy_ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
    limit: 1
  register: result
  ignore_errors: true

- name: List all VDI user sessions with fetch_all
  nutanix.ncp.ntnx_files_vdi_user_sessions_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    replication_policy_ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix PC VDI synchronization user sessions info v4 API.
        - It can be a single VDI synchronization user session if External ID is provided.
        - List of multiple VDI synchronization user sessions if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0",
            "owner_file_server_ext_id": "bb94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c6",
            "user_name": "example-domain\\example-user"
        }
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false
error:
    description: This indicates the error message if any error occurred during the task execution
    returned: when an error occurs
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
    sample: "Failed generating VDI user sessions info spec"
ext_id:
    description: The External ID of the VDI synchronization user session.
    returned: when external ID is provided
    type: str
    sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
total_available_results:
    description: The total number of available VDI synchronization user sessions in PC.
    returned: when all VDI synchronization user sessions are fetched
    type: int
    sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_replication_policies_api_instance,
)
from ..module_utils.v4.files.helpers import get_vdi_user_session  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    list_entities,
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        file_server_ext_id=dict(type="str", required=True),
        replication_policy_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str"),
    )
    return module_args


def get_vdi_user_session_using_ext_id(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    replication_policy_ext_id = module.params.get("replication_policy_ext_id")
    ext_id = module.params.get("ext_id")
    resp = get_vdi_user_session(
        module,
        api_instance,
        file_server_ext_id,
        replication_policy_ext_id,
        ext_id,
    )
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_vdi_user_sessions(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    replication_policy_ext_id = module.params.get("replication_policy_ext_id")
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating VDI user sessions info spec", **result)

    kwargs["fileServerExtId"] = file_server_ext_id
    kwargs["replicationPolicyExtId"] = replication_policy_ext_id

    try:
        resp = list_entities(
            api_instance.list_vdi_user_sessions,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching VDI user sessions info",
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
    api_instance = get_replication_policies_api_instance(module)
    if module.params.get("ext_id"):
        get_vdi_user_session_using_ext_id(module, api_instance, result)
    else:
        get_vdi_user_sessions(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
