#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_vpn_vendor_configs_info_v2
short_description: Fetch VPN vendor configurations info in Nutanix Prism Central
version_added: "2.7.0"
description:
  - This module allows you to fetch VPN vendor configurations for a VPN connection in Nutanix Prism Central.
  - If C(vpn_connection_ext_id) is provided, list multiple VPN vendor configurations optionally filtered or paginated.
  - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(List VPN vendor configs) -
      Required Roles: Consumer, Developer, Network Infra Admin, Operator,
      Prism Admin, Prism Viewer, Project Admin, Super Admin,
      Virtual Machine Admin, Virtual Machine Operator, Virtual Machine Viewer,
      VPC Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=networking)"
options:
  vpn_connection_ext_id:
    description:
      - The external ID of the VPN connection.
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
- name: List all VPN vendor configs for VPN connection
  nutanix.ncp.ntnx_vpn_vendor_configs_info_v2:
    vpn_connection_ext_id: "11111111-2222-3333-4444-555555555555"
  register: result
  ignore_errors: true

- name: List VPN vendor configs with filter
  nutanix.ncp.ntnx_vpn_vendor_configs_info_v2:
    vpn_connection_ext_id: "11111111-2222-3333-4444-555555555555"
    filter: "name eq 'vpn_appliance_name'"
  register: result
  ignore_errors: true

- name: List VPN vendor configs with limit
  nutanix.ncp.ntnx_vpn_vendor_configs_info_v2:
    vpn_connection_ext_id: "11111111-2222-3333-4444-555555555555"
    limit: 1
  register: result
  ignore_errors: true

- name: List all VPN vendor configs with fetch_all
  nutanix.ncp.ntnx_vpn_vendor_configs_info_v2:
    vpn_connection_ext_id: "11111111-2222-3333-4444-555555555555"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix PC VPN vendor configs info v4 API.
    - List of multiple VPN vendor configurations if External ID is not provided with optional filter or limit.
  returned: always
  type: dict
  sample:
    {
      "ext_id": "22222222-3333-4444-5555-666666666666",
      "links": null,
      "metadata": {
        "category_ids": null,
        "owner_reference_id": "00000000-0000-0000-0000-000000000000",
        "owner_user_name": "admin",
        "project_name": "_internal",
        "project_reference_id": "00000000-0000-0000-0000-000000000000"
      },
      "name": "Cisco_ASA",
      "project_ext_id": "00000000-0000-0000-0000-000000000000",
      "tenant_id": null,
      "version": "9.12"
    }

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching vpn vendor configs info"

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution
  type: str
  returned: when an error occurs

failed:
  description: This field typically holds information about if the task have failed
  returned: always
  type: bool
  sample: false

vpn_connection_ext_id:
  description: External ID of the VPN connection
  type: str
  returned: always
  sample: "11111111-2222-3333-4444-555555555555"

total_available_results:
  description: The total number of available VPN vendor configs in PC.
  type: int
  returned: when all VPN vendor configs are fetched
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.network.api_client import (  # noqa: E402
    get_vpn_connections_api_instance,
)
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
        vpn_connection_ext_id=dict(type="str", required=True),
    )

    return module_args


def get_vpn_vendor_configs(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating vpn vendor configs info spec", **result)

    vpn_connection_ext_id = module.params.get("vpn_connection_ext_id")
    result["vpn_connection_ext_id"] = vpn_connection_ext_id

    try:
        resp = list_entities(
            api_instance.list_vpn_appliances_by_vpn_connection_id,
            kwargs=kwargs,
            vpnConnectionExtId=vpn_connection_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching vpn vendor configs info",
        )

    resp = strip_internal_attributes(resp.to_dict())
    total_available_results = resp.get("metadata", {}).get("total_available_results")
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
    api_instance = get_vpn_connections_api_instance(module)
    get_vpn_vendor_configs(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
