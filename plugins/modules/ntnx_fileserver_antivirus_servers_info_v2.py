#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_fileserver_antivirus_servers_info_v2
short_description: Fetch antivirus servers info of a file server in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about antivirus servers of a file server in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific antivirus server.
    - If C(ext_id) is not provided, list multiple antivirus servers optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get an Antivirus Server by ext_id) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all the Antivirus Servers) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    ext_id:
        description:
            - The external ID of the antivirus server.
            - If provided, the module will fetch details of the specific antivirus server.
        type: str
    file_server_ext_id:
        description:
            - The external ID of the file server to which the antivirus servers belong.
        type: str
        required: true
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
- name: Get antivirus server using ext_id
  nutanix.ncp.ntnx_fileserver_antivirus_servers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
  register: result
  ignore_errors: true

- name: List all antivirus servers of a file server
  nutanix.ncp.ntnx_fileserver_antivirus_servers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
  register: result
  ignore_errors: true

- name: List antivirus servers with filter
  nutanix.ncp.ntnx_fileserver_antivirus_servers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    filter: "partnerServiceName eq 'icap-service'"
  register: result
  ignore_errors: true

- name: List antivirus servers with limit
  nutanix.ncp.ntnx_fileserver_antivirus_servers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    limit: 1
  register: result
  ignore_errors: true

- name: List all antivirus servers with fetch_all
  nutanix.ncp.ntnx_fileserver_antivirus_servers_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "dc472dac-e150-44ea-9d28-d7e03c600681"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix PC antivirus servers info v4 API.
        - It can be a single antivirus server if External ID is provided.
        - List of multiple antivirus servers if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "address": {
                "ipv4": {
                    "prefix_length": 32,
                    "value": "10.1.1.10"
                },
                "ipv6": null,
                "fqdn": null
            },
            "connection_status": "NOT_TESTED",
            "description": "Antivirus server created by Ansible",
            "ext_id": "18f78959-14a6-4c47-b5db-920460c4b668",
            "links": null,
            "partner_service_name": "icap-service",
            "port": 1344,
            "tenant_id": null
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
ext_id:
    description: The external ID of the antivirus server.
    returned: when external ID is provided
    type: str
    sample: "18f78959-14a6-4c47-b5db-920460c4b668"
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching antivirus servers info"
total_available_results:
    description: The total number of available antivirus servers in PC.
    returned: when all antivirus servers are fetched
    type: int
    sample: 3
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_antivirus_servers_api_instance,
)
from ..module_utils.v4.files.helpers import get_antivirus_server  # noqa: E402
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
    )
    return module_args


def get_antivirus_server_using_ext_id(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    ext_id = module.params.get("ext_id")
    resp = get_antivirus_server(module, api_instance, file_server_ext_id, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_antivirus_servers(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating antivirus servers info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_antivirus_servers,
            kwargs=kwargs,
            fileServerExtId=file_server_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching antivirus servers info",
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
    api_instance = get_antivirus_servers_api_instance(module)
    if module.params.get("ext_id"):
        get_antivirus_server_using_ext_id(module, api_instance, result)
    else:
        get_antivirus_servers(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
