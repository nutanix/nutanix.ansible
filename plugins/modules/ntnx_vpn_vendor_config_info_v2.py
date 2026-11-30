#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_vpn_vendor_config_info_v2
short_description: Fetch VPN vendor configuration info in Nutanix Prism Central
version_added: "2.7.0"
description:
  - This module allows you to fetch VPN vendor configuration for a VPN connection in Nutanix Prism Central.
  - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get third-party VPN appliance configuration) -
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
  ext_id:
    description:
      - The external ID of the VPN appliance.
    type: str
    required: true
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
- name: Get VPN vendor config for VPN connection
  nutanix.ncp.ntnx_vpn_vendor_config_info_v2:
    vpn_connection_ext_id: "11111111-2222-3333-4444-555555555555"
    ext_id: "22222222-3333-4444-5555-666666666666"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix PC VPN vendor config info v4 API.
    - VPN appliance vendor configuration as text.
  returned: always
  type: str
  sample: "vpn configuration text for appliance"

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching vpn vendor config info"

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution
  type: str
  returned: when an error occurs

failed:
  description: This field typically holds information about if the task have failed
  returned: always
  type: bool
  sample: false

ext_id:
  description: External ID of the VPN appliance
  type: str
  returned: when external ID is provided
  sample: "7bea69e9-684c-4736-7805-d658ee17c1b6"

vpn_connection_ext_id:
  description: External ID of the VPN connection
  type: str
  returned: always
  sample: "11111111-2222-3333-4444-555555555555"
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.network.api_client import (  # noqa: E402
    get_vpn_connections_api_instance,
)
from ..module_utils.v4.utils import raise_api_exception  # noqa: E402

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    module_args = dict(
        vpn_connection_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str", required=True),
    )

    return module_args


def get_vpn_vendor_config(module, api_instance, result):
    vpn_connection_ext_id = module.params.get("vpn_connection_ext_id")
    ext_id = module.params.get("ext_id")
    result["vpn_connection_ext_id"] = vpn_connection_ext_id
    result["ext_id"] = ext_id
    try:
        resp = api_instance.get_vpn_appliance_for_vpn_connection_by_id(
            vpnConnectionExtId=vpn_connection_ext_id, extId=ext_id
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching vpn vendor config info",
        )

    # Response is plain text string
    if isinstance(resp, str):
        result["response"] = resp
    elif hasattr(resp, "to_dict"):
        result["response"] = resp.to_dict()
    else:
        result["response"] = str(resp)


def run_module():
    module = BaseInfoModule(
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        skip_info_args=True,
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_vpn_connections_api_instance(module)
    get_vpn_vendor_config(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
