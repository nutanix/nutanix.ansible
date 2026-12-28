#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_dashboards_info_v2
short_description: Fetch dashboards info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about dashboards in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific dashboard.
    - If C(fetch_dashboard_settings) is true, fetch the global dashboard settings.
    - If C(ext_id) is not provided, list multiple dashboards optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get dashboard by ext_id) -
      Required Roles: Consumer, Developer, Intelligent Ops Admin, NCM Admin, NCM Viewer, Operator, Project Admin, Project Manager
    - >-
      B(List all the dashboards) -
      Required Roles: Consumer, Developer, Intelligent Ops Admin, NCM Admin, NCM Viewer, Operator, Project Admin, Project Manager
    - >-
      B(Get global dashboard settings) -
      Required Roles: Consumer, Developer, Intelligent Ops Admin, NCM Admin, NCM Viewer, Operator, Project Admin, Project Manager,
      Self-Service Admin (deprecated)
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=opsmgmt)"
options:
    ext_id:
        description:
            - The external ID of the dashboard.
            - If provided, fetch details of the specific dashboard.
        type: str
        required: false
    fetch_dashboard_settings:
        description:
            - If true, fetch the global dashboard settings instead of dashboards.
            - Cannot be used together with C(ext_id).
        type: bool
        required: false
        default: false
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
- name: Get dashboard using ext_id
  nutanix.ncp.ntnx_dashboards_info_v2:
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
  register: result
  ignore_errors: true

- name: List all dashboards
  nutanix.ncp.ntnx_dashboards_info_v2:
  register: result
  ignore_errors: true

- name: List dashboards with filter
  nutanix.ncp.ntnx_dashboards_info_v2:
    filter: "name eq 'ansible-dashboard'"
  register: result
  ignore_errors: true

- name: List dashboards with limit
  nutanix.ncp.ntnx_dashboards_info_v2:
    limit: 1
  register: result
  ignore_errors: true

- name: List all dashboards with fetch_all
  nutanix.ncp.ntnx_dashboards_info_v2:
    fetch_all: true
  register: result
  ignore_errors: true

- name: Get global dashboard settings
  nutanix.ncp.ntnx_dashboards_info_v2:
    fetch_dashboard_settings: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix PC dashboards info v4 API.
        - It can be a single dashboard if External ID is provided.
        - It can be the global dashboard settings if C(fetch_dashboard_settings) is true.
        - List of multiple dashboards if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "description": "Dashboard created by Ansible",
            "ext_id": "2e40ff57-20aa-4d2b-b179-298db969c20d",
            "global_filters": null,
            "is_home_dashboard": false,
            "is_system_defined": false,
            "last_updated_time": "2026-12-28T07:32:05.735594+00:00",
            "layout": {
                "bounds": null,
                "heading": "Main layout",
                "nodes": [
                    {
                        "node_info": {
                            "widget_info": {
                                "entity_type": "VM",
                                "heading": "VM count",
                                "size": "SMALL",
                                "type": "COUNT_SUMMARY",
                                "widget_id": "vm-count-widget"
                            }
                        }
                    }
                ],
                "type": "GRID_LAYOUT"
            },
            "links": null,
            "name": "ansible-dashboard",
            "owner_name": "admin",
            "tenant_id": null,
            "type": null,
            "widget_relations": null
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
    description: External ID of the dashboard.
    returned: when external ID is provided
    type: str
    sample: "2e40ff57-20aa-4d2b-b179-298db969c20d"
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching dashboards info"
total_available_results:
    description: The total number of available dashboards in PC.
    returned: when all dashboards are fetched
    type: int
    sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.opsmgmt.api_client import (  # noqa: E402
    get_dashboard_api_instance,
    get_dashboard_settings_api_instance,
)
from ..module_utils.v4.opsmgmt.helpers import (  # noqa: E402
    get_dashboard,
    get_dashboard_settings,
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
        fetch_dashboard_settings=dict(type="bool", default=False),
    )
    return module_args


def get_dashboard_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_dashboard(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_dashboard_settings_info(module, result):
    api_instance = get_dashboard_settings_api_instance(module)
    resp = get_dashboard_settings(module, api_instance)
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_dashboards(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating dashboards info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_dashboards,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching dashboards info",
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
            ("ext_id", "fetch_dashboard_settings"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    if module.params.get("fetch_dashboard_settings"):
        get_dashboard_settings_info(module, result)
    else:
        api_instance = get_dashboard_api_instance(module)
        if module.params.get("ext_id"):
            get_dashboard_using_ext_id(module, api_instance, result)
        else:
            get_dashboards(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
