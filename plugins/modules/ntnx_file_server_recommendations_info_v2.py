#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_recommendations_info_v2
short_description: Fetch file server recommendations info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about file server recommendations in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific recommendation.
    - If C(ext_id) is not provided, list multiple recommendations optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get recommendation by ext_id) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all the recommendations) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    file_server_ext_id:
        description:
            - The External ID of the file server.
        type: str
        required: true
    ext_id:
        description:
            - The External ID of the recommendation.
            - If provided, fetch details of the specific recommendation.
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
- name: Get file server recommendation using ext_id
  nutanix.ncp.ntnx_file_server_recommendations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "9e5d2c3b-1f4a-4e6b-8c7d-0a1b2c3d4e5f"
    ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
  register: result
  ignore_errors: true

- name: List all file server recommendations
  nutanix.ncp.ntnx_file_server_recommendations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "9e5d2c3b-1f4a-4e6b-8c7d-0a1b2c3d4e5f"
  register: result
  ignore_errors: true

- name: List file server recommendations with filter
  nutanix.ncp.ntnx_file_server_recommendations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "9e5d2c3b-1f4a-4e6b-8c7d-0a1b2c3d4e5f"
    filter: "recommendationType eq Files.Config.RecommendationType'SCALE_UP'"
  register: result
  ignore_errors: true

- name: List file server recommendations with limit
  nutanix.ncp.ntnx_file_server_recommendations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "9e5d2c3b-1f4a-4e6b-8c7d-0a1b2c3d4e5f"
    limit: 1
  register: result
  ignore_errors: true

- name: List all file server recommendations using fetch_all
  nutanix.ncp.ntnx_file_server_recommendations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "9e5d2c3b-1f4a-4e6b-8c7d-0a1b2c3d4e5f"
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix recommendations info v4 API.
    - It can be a single recommendation if External ID is provided.
    - List of multiple recommendations if External ID is not provided with optional filter or limit.
  returned: always
  type: dict
  sample:
    {
      "ext_id": "63311404-8b2e-4dbf-9e33-7848cc88d330",
      "links": null,
      "recommendation_type": "SCALE_UP",
      "recommended_vm_count": 4,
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
  description: The external ID of the recommendation.
  returned: when external ID is provided
  type: str
  sample: "63311404-8b2e-4dbf-9e33-7848cc88d330"

total_available_results:
  description: The total number of available recommendations in PC.
  returned: when all recommendations are fetched
  type: int
  sample: 3
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_recommendations_api_instance,
)
from ..module_utils.v4.files.helpers import get_recommendation  # noqa: E402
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
        ext_id=dict(type="str", required=False),
    )

    return module_args


def get_recommendation_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    resp = get_recommendation(module, api_instance, ext_id, file_server_ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_recommendations(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating recommendations info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_recommendations,
            kwargs=kwargs,
            fileServerExtId=file_server_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching recommendations info",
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
    api_instance = get_recommendations_api_instance(module)
    if module.params.get("ext_id"):
        get_recommendation_using_ext_id(module, api_instance, result)
    else:
        get_recommendations(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
