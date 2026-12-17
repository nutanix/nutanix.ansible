#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_locations_info_v2
short_description: Fetch locations information from Nutanix Central
version_added: "2.7.0"
description:
  - This module allows you to fetch information about locations in Nutanix Central.
  - If C(ext_id) is provided, fetch details of the specific location.
  - If C(ext_id) is not provided, list multiple locations optionally filtered or paginated.
  - This module uses PC v4 APIs based SDKs
notes:
  - >-
    This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
  - >-
    B(List locations) -
    Required Roles: Internal Super Admin, Nutanix Central Admin, Super Admin
  - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
  ext_id:
    description:
      - The external ID of the location.
      - If provided, only the location with the given external ID is returned.
    type: str
    required: false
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
- name: Fetch a specific location using external ID
  nutanix.ncp.ntnx_locations_info_v2:
    ext_id: "fbf9b478-c4e4-4a19-a292-38f187cd9f28"
  register: result
  ignore_errors: true

- name: List all locations
  nutanix.ncp.ntnx_locations_info_v2:
  register: result
  ignore_errors: true

- name: List locations with a filter
  nutanix.ncp.ntnx_locations_info_v2:
    filter: "country eq 'India'"
  register: result
  ignore_errors: true

- name: List locations with a limit
  nutanix.ncp.ntnx_locations_info_v2:
    limit: 1
  register: result
  ignore_errors: true

- name: List all locations with fetch_all
  nutanix.ncp.ntnx_locations_info_v2:
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix locations info v4 API. The host is Nutanix Central (PC).
    - It can be a single location if external ID is provided.
    - It can be a list of multiple locations if external ID is not provided with optional filter, limit, or fetch_all.
  returned: always
  type: dict
  sample:
    {
      "coordinates": {
          "latitude": 12.9716,
          "longitude": 77.5946
      },
      "country": "India",
      "ext_id": "fbf9b478-c4e4-4a19-a292-38f187cd9f28",
      "links": null,
      "name": "Bangalore",
      "state": "Karnataka",
      "tenant_id": null
    }

changed:
  description: This indicates whether the task resulted in any changes. Always false for info modules.
  returned: always
  type: bool
  sample: false

ext_id:
  description: The external ID of the location.
  returned: when external ID is provided
  type: str
  sample: "fbf9b478-c4e4-4a19-a292-38f187cd9f28"

total_available_results:
  description: The total number of available locations in Nutanix Central.
  returned: when all locations are fetched
  type: int
  sample: 3

msg:
  description: This indicates the message if any message occurred.
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching locations info"

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution.
  returned: when an error occurs
  type: str

failed:
  description: This field typically holds information about if the task have failed.
  returned: when something fails
  type: bool
  sample: false
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_locations_api_instance,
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
        ext_id=dict(type="str"),
    )

    return module_args


def get_location_using_ext_id(module, locations, result):
    ext_id = module.params.get("ext_id")
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating locations info spec", **result)

    kwargs["_filter"] = "extId eq '{0}'".format(ext_id)

    try:
        resp = list_entities(
            locations.list_locations,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching location info using ext_id",
        )

    result["ext_id"] = ext_id
    resp = strip_internal_attributes(resp.to_dict()).get("data")
    if not resp:
        result["response"] = {}
        result["msg"] = "Location with ext_id '{0}' not found".format(ext_id)
        return
    result["response"] = resp[0]


def get_locations(module, locations, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating locations info spec", **result)

    try:
        resp = list_entities(
            locations.list_locations,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching locations info",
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
    locations = get_locations_api_instance(module)
    if module.params.get("ext_id"):
        get_location_using_ext_id(module, locations, result)
    else:
        get_locations(module, locations, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
