#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_stats_info_v2
short_description: Fetch Nutanix Files analytics statistics
version_added: "2.7.0"
description:
    - This module allows you to fetch analytics statistics for Nutanix Files in Nutanix Prism Central.
    - Fetch file server statistics for a file server by providing C(file_server_ext_id).
    - Fetch antivirus server statistics by providing C(file_server_ext_id) and C(antivirus_server_ext_id).
    - Fetch statistics of a specific mount target by providing C(file_server_ext_id) and C(ext_id).
    - List statistics of all mount targets of a file server by providing only C(file_server_ext_id).
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get antivirus server statistics) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Files Viewer,
      Prism Admin, Prism Viewer, Super Admin
    - >-
      B(Get file server statistics) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(Get mount target statistics) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Files Viewer,
      Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all mount targets statistics) -
      Required Roles: File Server Security Admin, File Server Share Admin, Files Admin, Files Viewer,
      Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    file_server_ext_id:
        description:
            - The external identifier of the file server.
        type: str
        required: true
    ext_id:
        description:
            - The external identifier of the mount target.
            - When provided, statistics of the specific mount target are fetched.
            - When not provided, statistics of all mount targets of the file server are listed.
        type: str
        required: false
    antivirus_server_ext_id:
        description:
            - The external identifier of the antivirus server.
            - When provided, antivirus server statistics are fetched.
        type: str
        required: false
    fetch_file_server_stats:
        description:
            - When C(true), fetch the statistics of the file server itself.
        type: bool
        required: false
        default: false
    start_time:
        description:
            - The start time of the period for which stats should be reported.
            - The value should be in extended ISO-8601 format.
            - >-
              For example, start time of C(2022-04-23T01:23:45.678+09:00) would consider
              all stats starting at 1:23:45.678 on the 23rd of April 2022.
            - Details around ISO-8601 format can be found at U(https://www.iso.org/standard/70907.html)
        type: str
        required: true
    end_time:
        description:
            - The end time of the period for which stats should be reported.
            - The value should be in extended ISO-8601 format.
            - >-
              For example, end time of C(2022-04-23T13:23:45.678+09:00) would consider
              all stats till 13:23:45.678 on the 23rd of April 2022.
            - Details around ISO-8601 format can be found at U(https://www.iso.org/standard/70907.html)
        type: str
        required: true
    sampling_interval:
        description:
            - The sampling interval in seconds at which statistical data should be collected.
            - For example, if you want performance statistics every 30 seconds, then provide the value as 30.
        type: int
        required: false
    stat_type:
        description:
            - The operator to use while performing down-sampling on stats data.
            - Allowed values are SUM, MIN, MAX, AVG, COUNT and LAST.
            - C(SUM) - Aggregation with sum of all values.
            - C(MIN) - Aggregation containing lowest of all values.
            - C(MAX) - Aggregation containing highest of all values.
            - C(AVG) - Aggregation indicating mean or average of all values.
            - C(COUNT) - Aggregation containing total count of values.
            - C(LAST) - Aggregation containing only the last recorded value.
        type: str
        required: false
        choices:
            - SUM
            - MIN
            - MAX
            - AVG
            - COUNT
            - LAST
    filter:
        description:
            - A URL query parameter that allows clients to filter a collection of resources.
            - Applicable only while listing mount targets statistics.
            - The filter can be applied to the following fields C(extId).
        type: str
        required: false
    select:
        description:
            - A URL query parameter that allows clients to request a specific set of properties for each entity or complex type.
            - >-
              Expression specified with the C($select) must conform to the OData V4.01 URL conventions.
            - >-
              If a C($select) expression consists of a single select item that is an asterisk (i.e., *),
              then all properties on the matching resource will be returned.
        type: str
        required: false
    page:
        description:
            - A URL query parameter that specifies the page number of the result set.
            - It must be a positive integer between 0 and the maximum number of pages that are available for that resource.
            - Any number out of this range might lead to no results.
            - Applicable only while listing mount targets statistics.
        type: int
        required: false
    limit:
        description:
            - A URL query parameter that specifies the total number of records returned in the result set.
            - Must be a positive integer between 1 and 100.
            - Any number out of this range will lead to a validation error.
            - If the limit is not provided, a default value of 50 records will be returned in the result set.
            - Applicable only while listing mount targets statistics.
        type: int
        required: false
    fetch_all:
        description:
            - When C(true), paginate through the list API until all available entities are returned.
              C(page) and C(limit) are ignored; each request uses the maximum page size (100).
            - When C(false), return a single page (API default limit).
            - Applicable only while listing mount targets statistics.
        type: bool
        required: false
        default: false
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
- name: Fetch mount target statistics by ext_id
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
    sampling_interval: 300
    stat_type: "AVG"
  register: result

- name: List all mount targets statistics of a file server
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
  register: result

- name: List mount targets statistics with a filter
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
    filter: "extId eq '9c1e537d-6777-4c22-5d41-ddd0c3337aa9'"
  register: result

- name: List mount targets statistics with a limit
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
    limit: 1
  register: result

- name: List all mount targets statistics using fetch_all
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
    fetch_all: true
  register: result

- name: Fetch file server statistics
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    fetch_file_server_stats: true
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
  register: result

- name: Fetch antivirus server statistics
  nutanix.ncp.ntnx_file_server_stats_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    file_server_ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    antivirus_server_ext_id: "18f78959-14a6-4c47-b5db-920460c4b668"
    start_time: "2025-05-04T10:30:10.000+00:00"
    end_time: "2025-05-04T11:30:10.000+00:00"
  register: result
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix Files analytics info v4 API.
        - It can be the file server statistics when C(fetch_file_server_stats) is true.
        - It can be the antivirus server statistics when C(antivirus_server_ext_id) is provided.
        - It can be a single mount target statistics when C(ext_id) is provided.
        - It can be a list of mount targets statistics when only C(file_server_ext_id) is provided.
    type: dict
    returned: always
    sample:
        {
            "average_iops": [
                {
                    "timestamp": "2025-05-04T10:35:00+00:00",
                    "value": 0
                }
            ],
            "average_latency_us": [
                {
                    "timestamp": "2025-05-04T10:35:00+00:00",
                    "value": 0
                }
            ],
            "ext_id": "9c1e537d-6777-4c22-5d41-ddd0c3337aa9",
            "number_of_connections": [
                {
                    "timestamp": "2025-05-04T10:35:00+00:00",
                    "value": 0
                }
            ],
            "number_of_files": [
                {
                    "timestamp": "2025-05-04T10:35:00+00:00",
                    "value": 0
                }
            ],
            "used_bytes": [
                {
                    "timestamp": "2025-05-04T10:35:00+00:00",
                    "value": 0
                }
            ]
        }
ext_id:
    description:
        - The external identifier of the mount target when C(ext_id) is provided.
    returned: when C(ext_id) is provided
    type: str
    sample: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
file_server_ext_id:
    description:
        - The external identifier of the file server.
    returned: always
    type: str
    sample: "a1b2c3d4-0000-1111-2222-333344445555"
total_available_results:
    description: The total number of available mount targets statistics.
    returned: when listing mount targets statistics
    type: int
    sample: 2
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
    sample: "Api Exception raised while fetching mount target stats info"
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import get_analytics_api_instance  # noqa: E402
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
        antivirus_server_ext_id=dict(type="str"),
        fetch_file_server_stats=dict(type="bool", default=False),
        start_time=dict(type="str", required=True),
        end_time=dict(type="str", required=True),
        sampling_interval=dict(type="int"),
        stat_type=dict(
            type="str",
            choices=["SUM", "MIN", "MAX", "AVG", "COUNT", "LAST"],
        ),
        filter=dict(type="str"),
        select=dict(type="str"),
        page=dict(type="int"),
        limit=dict(type="int"),
        fetch_all=dict(type="bool", default=False),
    )
    return module_args


def _get_stats_kwargs(module):
    """Build the common stats query kwargs from the module params."""
    sg = SpecGenerator(module)
    kwargs, err = sg.get_stats_spec()
    if err:
        return None, err
    if module.params.get("select") is not None:
        kwargs["_select"] = module.params.get("select")
    return kwargs, None


def get_file_server_stats(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["file_server_ext_id"] = file_server_ext_id

    kwargs, err = _get_stats_kwargs(module)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating file server stats info Spec", **result)

    try:
        resp = api_instance.get_file_server_stats(extId=file_server_ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching file server stats info",
        )

    result["response"] = strip_internal_attributes(resp.to_dict()).get("data")


def get_antivirus_server_stats(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    antivirus_server_ext_id = module.params.get("antivirus_server_ext_id")
    result["file_server_ext_id"] = file_server_ext_id
    result["ext_id"] = antivirus_server_ext_id

    kwargs, err = _get_stats_kwargs(module)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating antivirus server stats info Spec", **result
        )

    try:
        resp = api_instance.get_antivirus_server_stats(
            fileServerExtId=file_server_ext_id,
            extId=antivirus_server_ext_id,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching antivirus server stats info",
        )

    result["response"] = strip_internal_attributes(resp.to_dict()).get("data")


def get_mount_target_stats(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    ext_id = module.params.get("ext_id")
    result["file_server_ext_id"] = file_server_ext_id
    result["ext_id"] = ext_id

    kwargs, err = _get_stats_kwargs(module)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating mount target stats info Spec", **result)

    try:
        resp = api_instance.get_mount_target_stats(
            fileServerExtId=file_server_ext_id,
            extId=ext_id,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching mount target stats info",
        )

    result["response"] = strip_internal_attributes(resp.to_dict()).get("data")


def list_mount_target_stats(module, api_instance, result):
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["file_server_ext_id"] = file_server_ext_id

    kwargs, err = _get_stats_kwargs(module)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating mount targets stats info Spec", **result
        )

    for key in ("page", "limit", "filter"):
        value = module.params.get(key)
        if value is not None:
            kwargs["_{0}".format(key)] = value
    if module.params.get("fetch_all"):
        kwargs["_fetch_all"] = True

    try:
        resp = list_entities(
            api_instance.list_mount_target_stats,
            kwargs=kwargs,
            fileServerExtId=file_server_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching mount targets stats info",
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
        skip_info_args=True,
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        mutually_exclusive=[
            ("ext_id", "antivirus_server_ext_id"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_analytics_api_instance(module)
    if module.params.get("fetch_file_server_stats"):
        get_file_server_stats(module, api_instance, result)
    elif module.params.get("antivirus_server_ext_id"):
        get_antivirus_server_stats(module, api_instance, result)
    elif module.params.get("ext_id"):
        get_mount_target_stats(module, api_instance, result)
    else:
        list_mount_target_stats(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
