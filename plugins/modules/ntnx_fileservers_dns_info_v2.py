#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_fileservers_dns_info_v2
short_description: Fetch DNS records of a file server in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch the DNS records of a file server in Nutanix Prism Central.
    - List the DNS records of the file server optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(List DNS records) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    file_server_ext_id:
        description:
            - The external ID of the file server whose DNS records are fetched.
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
- name: List all DNS records of a file server
  nutanix.ncp.ntnx_fileservers_dns_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "040bcac9-4f83-4515-8ff0-26dbf629be50"
  register: result
  ignore_errors: true

- name: List DNS records of a file server with filter
  nutanix.ncp.ntnx_fileservers_dns_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "040bcac9-4f83-4515-8ff0-26dbf629be50"
    filter: "isVerified eq true"
  register: result
  ignore_errors: true

- name: List DNS records of a file server with limit
  nutanix.ncp.ntnx_fileservers_dns_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "040bcac9-4f83-4515-8ff0-26dbf629be50"
    limit: 1
  register: result
  ignore_errors: true

- name: List all DNS records of a file server with fetch_all
  nutanix.ncp.ntnx_fileservers_dns_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "040bcac9-4f83-4515-8ff0-26dbf629be50"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix PC file server DNS records info v4 API.
        - List of the DNS records of the file server with optional filter or limit.
    returned: always
    type: dict
    sample:
        [
            {
                "ext_id": "b4fadc6b-8bfd-ac7b-5a6f-c9df11d4e7fc",
                "host_address": {
                    "fqdn": {
                        "value": "file-server-dns.example.com"
                    },
                    "ipv4": null,
                    "ipv6": null
                },
                "is_verified": true,
                "links": null,
                "ptr_record": {
                    "fqdn": null,
                    "ipv4": {
                        "prefix_length": 32,
                        "value": "10.96.96.29"
                    },
                    "ipv6": null
                },
                "tenant_id": null
            }
        ]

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
    sample: "Api Exception raised while fetching DNS records of file server info"

total_available_results:
    description: The total number of available DNS records of the file server in PC.
    returned: when all DNS records are fetched
    type: int
    sample: 2
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import get_dns_api_instance  # noqa: E402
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
    )

    return module_args


def get_dns_records(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating DNS records of file server info spec", **result
        )

    try:
        resp = list_entities(
            api_instance.list_dns_records,
            kwargs=kwargs,
            fileServerExtId=file_server_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching DNS records of file server info",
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
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_dns_api_instance(module)
    get_dns_records(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
