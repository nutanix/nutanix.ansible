#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_local_domain_info_v2
short_description: Fetch the local domain registered with Nutanix Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about the local domain registered with Nutanix Central.
    - The local domain is a singleton resource, so no external ID is required.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(View Local Domain) -
      Required Roles: Internal Super Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multidomain)"
options:
    read_timeout:
        description: Read timeout in milliseconds for API calls.
        type: int
        required: false
        default: 30000
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Get the local domain registered with Nutanix Central
  nutanix.ncp.ntnx_local_domain_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
"""

RETURN = r"""
response:
  description:
      - The response from the Nutanix PC local domain info v4 API.
      - It contains the local domain registered with Nutanix Central.
  returned: always
  type: dict
  sample:
    {
      "name": "my-domain",
      "target_url": "https://nutanix-central.example.com",
      "location": {
          "ext_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
          "name": "San Jose",
          "state": "California",
          "country": "USA",
          "coordinates": {
              "latitude": 45.79998676012279,
              "longitude": 45.57185558566464
          },
          "links": null,
          "tenant_id": null
      },
      "registration_status": {
          "state": "REGISTERED",
          "error_stage": null,
          "days_to_expiry": 21,
          "identity_provider_ext_id": "b41ab06d-e9d7-4660-9beb-f35a200b0033"
      },
      "connection_status": null
    }

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false

failed:
  description: This indicates whether the task failed
  returned: always
  type: bool
  sample: false
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_local_domain_api_instance,
)
from ..module_utils.v4.multidomain.helpers import get_local_domain  # noqa: E402
from ..module_utils.v4.utils import strip_internal_attributes  # noqa: E402

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    module_args = dict()

    return module_args


def get_local_domain_info(module, api_instance, result):
    resp = get_local_domain(module, api_instance)
    result["response"] = strip_internal_attributes(resp.to_dict())


def run_module():
    module = BaseInfoModule(
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        skip_info_args=True,
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_local_domain_api_instance(module)
    get_local_domain_info(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
