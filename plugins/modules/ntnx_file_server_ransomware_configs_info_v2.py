#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_ransomware_configs_info_v2
short_description: Fetch ransomware configurations of a file server in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about ransomware configurations of a file server in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific ransomware configuration.
    - If C(ext_id) is not provided, list multiple ransomware configurations optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get ransomware configuration by ext_id) -
      Required Roles: File Server Security Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all the ransomware configurations) -
      Required Roles: File Server Security Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    ext_id:
        description:
            - The external identifier of the ransomware config of the file server.
            - If provided, the module fetches details of the specific ransomware configuration.
        type: str
        required: false
    file_server_ext_id:
        description:
            - The external identifier of the file server.
        type: str
        required: true
    filter:
        description:
            - A URL query parameter that allows clients to filter a collection of resources.
            - The filter can be applied to the following fields C(fileExtensions).
        type: str
        required: false
    page:
        description:
            - A URL query parameter that specifies the page number of the result set.
            - It must be a positive integer between 0 and the maximum number of pages that are available for that resource.
            - Any number out of this range might lead to no results.
        type: int
        required: false
    limit:
        description:
            - A URL query parameter that specifies the total number of records returned in the result set.
            - Must be a positive integer between 1 and 100.
            - Any number out of this range will lead to a validation error.
            - If the limit is not provided, a default value of 50 records will be returned in the result set.
        type: int
        required: false
    read_timeout:
        description: Read timeout in milliseconds for API calls.
        type: int
        required: false
        default: 30000
    fetch_all:
        description:
            - When C(true), paginate through the list API until all available entities are returned.
              C(page) and C(limit) are ignored; each request uses the maximum page size (100).
            - When C(false), return a single page (API default limit).
            - Does not apply when fetching a single entity by C(ext_id).
        type: bool
        required: false
        default: false
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Get ransomware configuration using ext_id
  nutanix.ncp.ntnx_file_server_ransomware_configs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    ext_id: "6c183559-3228-4741-a373-0efbc0daa547"
  register: result

- name: List all ransomware configurations of a file server
  nutanix.ncp.ntnx_file_server_ransomware_configs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
  register: result

- name: List ransomware configurations with filter
  nutanix.ncp.ntnx_file_server_ransomware_configs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    filter: "fileExtensions/any(a:a eq '*.txt')"
  register: result

- name: List ransomware configurations with limit
  nutanix.ncp.ntnx_file_server_ransomware_configs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    limit: 1
  register: result

- name: List all ransomware configurations with fetch_all
  nutanix.ncp.ntnx_file_server_ransomware_configs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "cabf6b7d-b065-41fc-a516-98393e2e6964"
    fetch_all: true
  register: result
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix ransomware configs info v4 API.
        - It can be a single ransomware configuration if External ID is provided.
        - List of multiple ransomware configurations if External ID is not provided with optional filter, limit, or fetch_all.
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
ext_id:
    description:
        - The external ID of the ransomware configuration.
    returned: when C(ext_id) is provided
    type: str
    sample: "6c183559-3228-4741-a373-0efbc0daa547"
file_server_ext_id:
    description:
        - The external ID of the file server.
    returned: always
    type: str
    sample: "cabf6b7d-b065-41fc-a516-98393e2e6964"
total_available_results:
    description: The total number of available ransomware configurations for the file server.
    returned: when listing ransomware configurations
    type: int
    sample: 1
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false
error:
    description: This indicates the error message if any error occurred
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
    sample: "Api Exception raised while fetching ransomware configs info"
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_ransomware_configs_api_instance,
)
from ..module_utils.v4.files.helpers import get_ransomware_config  # noqa: E402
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
        ext_id=dict(type="str"),
        file_server_ext_id=dict(type="str", required=True),
        filter=dict(type="str"),
        page=dict(type="int"),
        limit=dict(type="int"),
        fetch_all=dict(type="bool", required=False, default=False),
    )
    return module_args


def get_ransomware_config_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id
    result["file_server_ext_id"] = file_server_ext_id
    resp = get_ransomware_config(module, api_instance, ext_id, file_server_ext_id)
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_ransomware_configs(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["file_server_ext_id"] = file_server_ext_id

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating ransomware configs info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_ransomware_configs,
            kwargs=kwargs,
            fileServerExtId=file_server_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching ransomware configs info",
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
        skip_info_args=True,
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        mutually_exclusive=[
            ("ext_id", "filter"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_ransomware_configs_api_instance(module)
    if module.params.get("ext_id"):
        get_ransomware_config_using_ext_id(module, api_instance, result)
    else:
        get_ransomware_configs(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
