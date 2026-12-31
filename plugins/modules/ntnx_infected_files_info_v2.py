#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_infected_files_info_v2
short_description: Fetch infected files info from a Nutanix file server
version_added: "2.7.0"
description:
    - This module allows you to fetch information about infected files on a file server in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific infected file.
    - If C(ext_id) is not provided, list multiple infected files optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get infected file by ext_id) -
      Required Roles: File Server Security Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all the infected files) -
      Required Roles: File Server Security Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    file_server_ext_id:
        description:
            - The external identifier of the file server.
        type: str
        required: true
    ext_id:
        description:
            - The external identifier of the infected file.
            - If provided, fetch details of the specific infected file.
        type: str
        required: false
    filter:
        description:
            - A URL query parameter that allows clients to filter a collection of resources.
            - The filter can be applied to the following fields C(isQuarantined), C(mountTargetExtId).
        type: str
        required: false
    orderby:
        description:
            - A URL query parameter that allows clients to specify the sort criteria for the returned list of objects.
        type: str
        required: false
    page:
        description:
            - A URL query parameter that specifies the page number of the result set.
            - It must be a positive integer between 0 and the maximum number of pages that are available for that resource.
        type: int
        required: false
    limit:
        description:
            - A URL query parameter that specifies the total number of records returned in the result set.
            - Must be a positive integer between 1 and 100.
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
- name: Get infected file using ext_id
  nutanix.ncp.ntnx_infected_files_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
    ext_id: "f69265ce-6a66-422f-a903-d8fc28727823"
  register: result
  ignore_errors: true

- name: List all infected files on a file server
  nutanix.ncp.ntnx_infected_files_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
  register: result
  ignore_errors: true

- name: List infected files with filter
  nutanix.ncp.ntnx_infected_files_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
    filter: "isQuarantined eq true"
  register: result
  ignore_errors: true

- name: List infected files with limit
  nutanix.ncp.ntnx_infected_files_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
    limit: 1
  register: result
  ignore_errors: true

- name: List all infected files with fetch_all
  nutanix.ncp.ntnx_infected_files_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "be78c879-2fb7-4d66-af3e-8dd5d3c6fe7b"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix infected files info v4 API.
        - It can be a single infected file if External ID is provided.
        - List of multiple infected files if External ID is not provided with optional filter, limit, or fetch_all.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "f69265ce-6a66-422f-a903-d8fc28727823",
            "file_path_in_file_server": "/share1/malware.txt",
            "is_quarantined": true,
            "mount_target_ext_id": "9c1e537d-6777-4c22-5d41-ddd0c3337aa9",
            "partner_server": "antivirus-partner-01",
            "path": "/malware.txt",
            "scan_time": "2027-01-15T06:26:51.524581+00:00",
            "threat_description": "EICAR-Test-File"
        }
ext_id:
    description: The external ID of the infected file.
    returned: when C(ext_id) is provided
    type: str
    sample: "f69265ce-6a66-422f-a903-d8fc28727823"
total_available_results:
    description: The total number of available infected files on the file server.
    returned: when listing infected files
    type: int
    sample: 5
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
    sample: "Api Exception raised while fetching infected files info"
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_infected_files_api_instance,
)
from ..module_utils.v4.files.helpers import get_infected_file  # noqa: E402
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
        ext_id=dict(type="str"),
        filter=dict(type="str"),
        orderby=dict(type="str"),
        page=dict(type="int"),
        limit=dict(type="int"),
        fetch_all=dict(type="bool", required=False, default=False),
    )
    return module_args


def get_infected_file_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id
    resp = get_infected_file(module, api_instance, ext_id, file_server_ext_id)
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_infected_files(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating infected files info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_infected_files,
            kwargs=kwargs,
            fileServerExtId=file_server_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching infected files info",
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
    api_instance = get_infected_files_api_instance(module)
    if module.params.get("ext_id"):
        get_infected_file_using_ext_id(module, api_instance, result)
    else:
        get_infected_files(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
