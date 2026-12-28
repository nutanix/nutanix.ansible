#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_dashboard_v2
short_description: Create, Update, Delete dashboards in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to create, update, and delete dashboards in Nutanix Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Dashboard) -
      Required Roles: Intelligent Ops Admin, NCM Admin, Project Admin, Project Manager
    - >-
      B(Update a Dashboard) -
      Required Roles: Intelligent Ops Admin, NCM Admin, Project Admin, Project Manager
    - >-
      B(Delete a Dashboard) -
      Required Roles: Intelligent Ops Admin, NCM Admin, Project Admin, Project Manager
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=opsmgmt)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create dashboard.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update dashboard.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete dashboard.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external ID of the dashboard.
            - Required for update and delete operations.
        type: str
        required: false
    name:
        description:
            - Name of the dashboard.
            - Required for create operation.
        type: str
        required: false
    description:
        description:
            - Description of the dashboard.
        type: str
        required: false
    type:
        description:
            - Type of the dashboard, set for system defined dashboards.
        type: str
        choices:
            - COST
            - PERFORMANCE
            - SECURITY
            - USAGE
        required: false
    is_home_dashboard:
        description:
            - Indicates if the dashboard is the home dashboard.
        type: bool
        required: false
    layout:
        description:
            - Specification of the dashboard.
        type: dict
        required: false
        suboptions:
            heading:
                description:
                    - Name of the layout in the dashboard.
                type: str
                required: false
            type:
                description:
                    - Type of the layout in the dashboard.
                type: str
                choices:
                    - GRID_LAYOUT
                required: true
            bounds:
                description:
                    - Bounds of the widget in the dashboard.
                type: list
                elements: dict
                required: false
                suboptions:
                    x:
                        description:
                            - X position of the widget/layout in the dashboard.
                        type: int
                        required: true
                    y:
                        description:
                            - Y position of the widget/layout in the dashboard.
                        type: int
                        required: true
                    width:
                        description:
                            - Width of the widget/layout in the dashboard.
                        type: int
                        required: true
                    height:
                        description:
                            - Height of the widget/layout in the dashboard.
                        type: int
                        required: true
            nodes:
                description:
                    - List of nodes in the dashboard.
                type: list
                elements: dict
                required: false
                suboptions:
                    node_info:
                        description:
                            - Information of the node in the dashboard.
                            - This is a polymorphic attribute that can be a nested layout or a widget.
                        type: dict
                        required: false
                        suboptions:
                            layout:
                                description:
                                    - A nested grid layout node in the dashboard.
                                type: dict
                                required: false
                                suboptions:
                                    heading:
                                        description:
                                            - Name of the layout in the dashboard.
                                        type: str
                                        required: false
                                    type:
                                        description:
                                            - Type of the layout in the dashboard.
                                        type: str
                                        choices:
                                            - GRID_LAYOUT
                                        required: true
                                    bounds:
                                        description:
                                            - Bounds of the widget in the dashboard.
                                        type: list
                                        elements: dict
                                        required: false
                                        suboptions:
                                            x:
                                                description:
                                                    - X position of the widget/layout in the dashboard.
                                                type: int
                                                required: true
                                            y:
                                                description:
                                                    - Y position of the widget/layout in the dashboard.
                                                type: int
                                                required: true
                                            width:
                                                description:
                                                    - Width of the widget/layout in the dashboard.
                                                type: int
                                                required: true
                                            height:
                                                description:
                                                    - Height of the widget/layout in the dashboard.
                                                type: int
                                                required: true
                                    nodes:
                                        description:
                                            - List of widget nodes contained in this nested layout.
                                        type: list
                                        elements: dict
                                        required: false
                                        suboptions:
                                            node_info:
                                                description:
                                                    - Information of the node in the dashboard.
                                                type: dict
                                                required: false
                                                suboptions:
                                                    widget:
                                                        description:
                                                            - A widget node in the dashboard.
                                                        type: dict
                                                        required: false
                                                        suboptions: &widget_suboptions
                                                            widget_info:
                                                                description:
                                                                    - This describes the details of the widget.
                                                                    - This is a polymorphic attribute that can be a
                                                                      predefined widget template or a custom widget
                                                                      configuration.
                                                                type: dict
                                                                required: true
                                                                suboptions:
                                                                    widget_template:
                                                                        description:
                                                                            - Configuration of a predefined widget.
                                                                        type: dict
                                                                        required: false
                                                                        suboptions:
                                                                            widget_template:
                                                                                description:
                                                                                    - Type of the predefined widget.
                                                                                type: str
                                                                                required: false
                                                                                choices: &widget_template_choices
                                                                                    - CLUSTER_LICENSE_TABLE
                                                                                    - MULTICLUSTER_LICENSE_SUMMARY
                                                                                    - ALERTS_HISTOGRAM
                                                                                    - BLOCKS_SUMMARY
                                                                                    - IGNORE_TIME_WINDOW_TABLE
                                                                                    - CLUSTER_CPU_RUNWAY_CHART
                                                                                    - CLUSTER_MEMORY_RUNWAY_CHART
                                                                                    - CLUSTER_STORAGE_RUNWAY_CHART
                                                                                    - CLUSTER_INACTIVE_VM_TABLE
                                                                                    - CLUSTER_CONSTRAINED_VM_TABLE
                                                                                    - CLUSTER_OVERPROVISIONED_VM_TABLE
                                                                                    - CLUSTER_BULLY_VM_TABLE
                                                                                    - CLUSTER_POTENTIAL_CPU_RECLAIM
                                                                                    - CLUSTER_POTENTIAL_MEMORY_RECLAIM
                                                                                    - CLUSTER_POTENTIAL_STORAGE_RECLAIM
                                                                                    - VCENTER_BLOCKS_SUMMARY
                                                                                    - VCENTER_CPU_RUNWAY_CHART
                                                                                    - VCENTER_MEMORY_RUNWAY_CHART
                                                                                    - VCENTER_INACTIVE_VM_TABLE
                                                                                    - VCENTER_CONSTRAINED_VM_TABLE
                                                                                    - VCENTER_OVERPROVISIONED_VM_TABLE
                                                                                    - VCENTER_BULLY_VM_TABLE
                                                                                    - VCENTER_POTENTIAL_CPU_RECLAIM
                                                                                    - VCENTER_POTENTIAL_MEMORY_RECLAIM
                                                                                    - VCENTER_POTENTIAL_STORAGE_RECLAIM
                                                                                    - ACCOUNT_OVERVIEW
                                                                                    - ALERTS_TIMELINE
                                                                                    - ALERTS_COUNT
                                                                                    - ANOMALIES_COUNT
                                                                                    - IMPACTED_CLUSTER
                                                                                    - VM_EFFICIENCY
                                                                                    - CLUSTER_RUNWAY
                                                                            data_criteria:
                                                                                description:
                                                                                    - Filtering, sorting and limit
                                                                                      properties for the data to
                                                                                      collected.
                                                                                type: dict
                                                                                required: false
                                                                                suboptions: &data_criteria_suboptions
                                                                                    filter_criteria:
                                                                                        description:
                                                                                            - OData criteria that will
                                                                                              be used to filter the
                                                                                              returned data.
                                                                                        type: str
                                                                                        required: false
                                                                                    sort_column:
                                                                                        description:
                                                                                            - Entity Property based on
                                                                                              which the result data is
                                                                                              to be sorted.
                                                                                        type: str
                                                                                        required: false
                                                                                    sort_order:
                                                                                        description:
                                                                                            - Order of sorting.
                                                                                        type: str
                                                                                        required: false
                                                                                        choices:
                                                                                            - ASCENDING
                                                                                            - DESCENDING
                                                                                    limit:
                                                                                        description:
                                                                                            - Limit on the maximum
                                                                                              number of entities to be
                                                                                              represented in the widget.
                                                                                        type: int
                                                                                        required: false
                                                                                    sort_key:
                                                                                        description:
                                                                                            - Aggregation to be used
                                                                                              while sorting time-series
                                                                                              data.
                                                                                        type: str
                                                                                        required: false
                                                                                        choices:
                                                                                            - MAX
                                                                                            - MIN
                                                                                            - FIRST
                                                                                            - LAST
                                                                                            - LATEST
                                                                                    custom_parameters:
                                                                                        description:
                                                                                            - Generic key value pair
                                                                                              used for custom
                                                                                              attributes.
                                                                                        type: list
                                                                                        elements: dict
                                                                                        required: false
                                                                                        suboptions: &kvpair_suboptions
                                                                                            name:
                                                                                                description:
                                                                                                    - The key of the
                                                                                                      key value pair.
                                                                                                type: str
                                                                                                required: false
                                                                                            value:
                                                                                                description:
                                                                                                    - The value
                                                                                                      associated with
                                                                                                      the key.
                                                                                                type: raw
                                                                                                required: false
                                                                    widget_config:
                                                                        description:
                                                                            - Custom configuration of the widget.
                                                                        type: dict
                                                                        required: false
                                                                        suboptions: &widget_config_suboptions
                                                                            entity_type:
                                                                                description:
                                                                                    - Entity type for which data needs
                                                                                      to be shown in the widget/section.
                                                                                type: str
                                                                                required: false
                                                                                choices: &entity_type_choices
                                                                                    - VM
                                                                                    - CLUSTER
                                                                                    - HOST
                                                                                    - CONTAINER
                                                                                    - DISK
                                                                                    - VIRTUAL_DISK
                                                                                    - VCENTER_VM
                                                                                    - VCENTER_CLUSTER
                                                                                    - VCENTER_HOST
                                                                                    - VCENTER_DATASTORE
                                                                                    - ALERT
                                                                                    - EVENT
                                                                                    - AUDIT
                                                                                    - PLAYBOOK
                                                                                    - VOLUME_GROUPS
                                                                                    - CONFIG
                                                                                    - RECOVERY_PLAN_JOB
                                                                                    - CATEGORY
                                                                                    - VULNERABILITY
                                                                                    - STIG_STATS
                                                                            heading:
                                                                                description:
                                                                                    - Heading for a widget.
                                                                                type: str
                                                                                required: false
                                                                            description:
                                                                                description:
                                                                                    - Description of the widget.
                                                                                type: str
                                                                                required: false
                                                                            fields:
                                                                                description:
                                                                                    - List of selected entity
                                                                                      attributes/metrics for the
                                                                                      widget.
                                                                                type: list
                                                                                elements: dict
                                                                                required: false
                                                                                suboptions: &widget_field_suboptions
                                                                                    label:
                                                                                        description:
                                                                                            - Human-readable label for
                                                                                              widget field.
                                                                                        type: str
                                                                                        required: true
                                                                                    name:
                                                                                        description:
                                                                                            - Entity attribute/metric
                                                                                              to be selected for the
                                                                                              widget.
                                                                                        type: str
                                                                                        required: true
                                                                                    aggregate_function:
                                                                                        description:
                                                                                            - Used to aggregate field
                                                                                              data from multiple values
                                                                                              across time range.
                                                                                        type: str
                                                                                        required: false
                                                                                        choices: &aggregate_choices
                                                                                            - SUM
                                                                                            - MAX
                                                                                            - MIN
                                                                                            - AVG
                                                                                            - LAST
                                                                                            - COUNT
                                                                                    unit:
                                                                                        description:
                                                                                            - Unit of the metric data
                                                                                              in the report.
                                                                                        type: str
                                                                                        required: false
                                                                                        choices: &unit_choices
                                                                                            - BYTES
                                                                                            - KIBIBYTES
                                                                                            - MEBIBYTES
                                                                                            - GIBIBYTES
                                                                                            - TEBIBYTES
                                                                                            - PEBIBYTES
                                                                                            - PERCENT
                                                                                            - HERTZ
                                                                                            - KILOHERTZ
                                                                                            - MEGAHERTZ
                                                                                            - GIGAHERTZ
                                                                                            - MICROSECONDS
                                                                                            - MILLISECONDS
                                                                                            - SECONDS
                                                                                            - KILOBYTES_PER_SECOND
                                                                                            - MEGABYTES_PER_SECOND
                                                                                            - GIGABYTES_PER_SECOND
                                                                                            - ABSOLUTE
                                                                                    thresholds:
                                                                                        description:
                                                                                            - List of thresholds.
                                                                                        type: list
                                                                                        elements: dict
                                                                                        required: false
                                                                                        suboptions: &threshold_suboptions
                                                                                            start_range:
                                                                                                description:
                                                                                                    - Start range of
                                                                                                      the threshold.
                                                                                                type: float
                                                                                                required: true
                                                                                            end_range:
                                                                                                description:
                                                                                                    - End range of the
                                                                                                      threshold.
                                                                                                type: float
                                                                                                required: true
                                                                                            color:
                                                                                                description:
                                                                                                    - Color of the
                                                                                                      threshold.
                                                                                                type: str
                                                                                                required: true
                                                                                    compound_metric:
                                                                                        description:
                                                                                            - Defines a compound metric
                                                                                              calculated from up to two
                                                                                              base metrics using a
                                                                                              formula.
                                                                                        type: dict
                                                                                        required: false
                                                                                        suboptions:
                                                                                            operands:
                                                                                                description:
                                                                                                    - List of compound
                                                                                                      metric operands
                                                                                                      used in the
                                                                                                      compound metric
                                                                                                      formula.
                                                                                                type: list
                                                                                                elements: dict
                                                                                                required: false
                                                                                                suboptions:
                                                                                                    label:
                                                                                                        description:
                                                                                                            - Human-readable
                                                                                                              label for
                                                                                                              widget
                                                                                                              field.
                                                                                                        type: str
                                                                                                        required: true
                                                                                                    name:
                                                                                                        description:
                                                                                                            - Entity
                                                                                                              attribute/metric
                                                                                                              to be
                                                                                                              selected
                                                                                                              for the
                                                                                                              widget.
                                                                                                        type: str
                                                                                                        required: true
                                                                                                    aggregate_function:
                                                                                                        description:
                                                                                                            - Used to
                                                                                                              aggregate
                                                                                                              field
                                                                                                              data from
                                                                                                              multiple
                                                                                                              values
                                                                                                              across
                                                                                                              time
                                                                                                              range.
                                                                                                        type: str
                                                                                                        required: false
                                                                                                        choices: *aggregate_choices
                                                                                                    unit:
                                                                                                        description:
                                                                                                            - Unit of
                                                                                                              the metric
                                                                                                              data in
                                                                                                              the
                                                                                                              report.
                                                                                                        type: str
                                                                                                        required: false
                                                                                                        choices: *unit_choices
                                                                                            formula:
                                                                                                description:
                                                                                                    - Mathematical
                                                                                                      formula combining
                                                                                                      operands using
                                                                                                      the supported
                                                                                                      operators.
                                                                                                type: str
                                                                                                required: false
                                                                            type:
                                                                                description:
                                                                                    - Type of widget configuration.
                                                                                type: str
                                                                                required: true
                                                                                choices: &widget_type_choices
                                                                                    - BAR_CHART
                                                                                    - LINE_CHART
                                                                                    - HISTOGRAM
                                                                                    - DATA_TABLE
                                                                                    - CONFIG_SUMMARY
                                                                                    - METRIC_SUMMARY_TEXT
                                                                                    - METRIC_SUMMARY_CHART
                                                                                    - COUNT_SUMMARY
                                                                                    - TEXT
                                                                                    - STATS_SUMMARY
                                                                                    - PIE_CHART
                                                                                    - GEO_MAP
                                                                                    - ALERT_LIST
                                                                            size:
                                                                                description:
                                                                                    - Size of the widget.
                                                                                type: str
                                                                                required: true
                                                                                choices: &widget_size_choices
                                                                                    - SMALL
                                                                                    - LARGE
                                                                                    - FULLSPAN
                                                                            repeat_criteria:
                                                                                description:
                                                                                    - Criteria for repeating a
                                                                                      widget/section.
                                                                                type: dict
                                                                                required: false
                                                                                suboptions: &repeat_criteria_suboptions
                                                                                    entity_type:
                                                                                        description:
                                                                                            - Entity type for which
                                                                                              data needs to be shown in
                                                                                              the widget/section.
                                                                                        type: str
                                                                                        required: true
                                                                                        choices: *entity_type_choices
                                                                                    repetition_rule:
                                                                                        description:
                                                                                            - Rule based on which the
                                                                                              widget/section will be
                                                                                              repeated.
                                                                                        type: str
                                                                                        required: false
                                                                            data_criteria:
                                                                                description:
                                                                                    - Filtering, sorting and limit
                                                                                      properties for the data to
                                                                                      collected.
                                                                                type: dict
                                                                                required: false
                                                                                suboptions: *data_criteria_suboptions
                                                                            time_filter:
                                                                                description:
                                                                                    - Time based filtering, can be done
                                                                                      on created and last occured
                                                                                      timestamp.
                                                                                type: str
                                                                                required: false
                                                                                choices: &time_filter_choices
                                                                                    - CREATED_TIME
                                                                                    - LAST_OCCURRED_TIME
                                                                            type_specific_configs:
                                                                                description:
                                                                                    - Widget type specific
                                                                                      configurations.
                                                                                type: list
                                                                                elements: dict
                                                                                required: false
                                                                                suboptions: *kvpair_suboptions
                                                                            widget_id:
                                                                                description:
                                                                                    - Identifier for a predefined
                                                                                      widget.
                                                                                type: str
                                                                                required: false
                            widget:
                                description:
                                    - A widget node in the dashboard.
                                type: dict
                                required: false
                                suboptions: *widget_suboptions
    widget_relations:
        description:
            - List of widget relations in the dashboard.
        type: list
        elements: dict
        required: false
        suboptions:
            parent_widget_id:
                description:
                    - ID of the parent widget in the dashboard.
                type: str
                required: false
            child_widget_id:
                description:
                    - ID of the child widget in the dashboard.
                type: str
                required: false
            relation_mappings:
                description:
                    - Attribute of the relation b/w two widgets in the dashboard.
                type: list
                elements: dict
                required: false
                suboptions: *kvpair_suboptions
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_operations_v2
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Create dashboard
  nutanix.ncp.ntnx_dashboard_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "ansible-dashboard"
    description: "Dashboard created by Ansible"
    is_home_dashboard: false
    layout:
      type: GRID_LAYOUT
      heading: "Main layout"
      nodes:
        - node_info:
            widget:
              widget_info:
                widget_config:
                  type: COUNT_SUMMARY
                  size: SMALL
                  entity_type: VM
                  heading: "VM count"
                  widget_id: "vm-count-widget"
  register: result
  ignore_errors: true

- name: Update dashboard
  nutanix.ncp.ntnx_dashboard_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
    name: "ansible-dashboard-updated"
    description: "Updated dashboard description"
    is_home_dashboard: true
    layout:
      type: GRID_LAYOUT
      heading: "Updated layout"
      nodes:
        - node_info:
            widget:
              widget_info:
                widget_config:
                  type: COUNT_SUMMARY
                  size: LARGE
                  entity_type: CLUSTER
                  heading: "Cluster count"
                  widget_id: "cluster-count-widget"
  register: result
  ignore_errors: true

- name: Delete dashboard
  nutanix.ncp.ntnx_dashboard_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "2e40ff57-20aa-4d2b-b179-298db969c20d"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting dashboard.
        - If the operation is create, it will return the created dashboard details.
        - If the operation is update, it will return the updated dashboard details.
        - If the operation is delete, the response will be empty.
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
                                "data_criteria": null,
                                "description": null,
                                "entity_type": "VM",
                                "fields": null,
                                "heading": "VM count",
                                "repeat_criteria": null,
                                "size": "SMALL",
                                "time_filter": null,
                                "type": "COUNT_SUMMARY",
                                "type_specific_configs": null,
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
ext_id:
    description:
        - The external ID of the dashboard.
    returned: always
    type: str
    sample: "2e40ff57-20aa-4d2b-b179-298db969c20d"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
skipped:
    description: This indicates whether the task was skipped
    returned: when module is idempotent
    type: bool
    sample: false
error:
    description: This indicates the error message if any error occurred
    returned: When an error occurs
    type: str
failed:
    description: This indicates whether the task failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error, module is idempotent or in check mode (in delete operation)
    type: str
    sample: "Api Exception raised while creating dashboard"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.opsmgmt.api_client import (  # noqa: E402
    get_dashboard_api_instance,
    get_etag,
)
from ..module_utils.v4.opsmgmt.helpers import get_dashboard  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_opsmgmt_py_client as opsmgmt_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as opsmgmt_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")

READ_ONLY_ATTRIBUTES = (
    "is_system_defined",
    "global_filters",
    "owner_name",
    "last_updated_time",
)


def _get_kv_pair_spec():
    return dict(
        name=dict(type="str"),
        value=dict(type="raw"),
    )


def _get_bounds_spec():
    return dict(
        x=dict(type="int", required=True),
        y=dict(type="int", required=True),
        width=dict(type="int", required=True),
        height=dict(type="int", required=True),
    )


def _get_data_criteria_spec():
    return dict(
        filter_criteria=dict(type="str"),
        sort_column=dict(type="str"),
        sort_order=dict(type="str", choices=["ASCENDING", "DESCENDING"]),
        limit=dict(type="int"),
        sort_key=dict(type="str", choices=["MAX", "MIN", "FIRST", "LAST", "LATEST"]),
        custom_parameters=dict(
            type="list",
            elements="dict",
            options=_get_kv_pair_spec(),
            obj=opsmgmt_sdk.KVPair,
        ),
    )


def _get_widget_field_spec():
    aggregate_choices = ["SUM", "MAX", "MIN", "AVG", "LAST", "COUNT"]
    unit_choices = [
        "BYTES",
        "KIBIBYTES",
        "MEBIBYTES",
        "GIBIBYTES",
        "TEBIBYTES",
        "PEBIBYTES",
        "PERCENT",
        "HERTZ",
        "KILOHERTZ",
        "MEGAHERTZ",
        "GIGAHERTZ",
        "MICROSECONDS",
        "MILLISECONDS",
        "SECONDS",
        "KILOBYTES_PER_SECOND",
        "MEGABYTES_PER_SECOND",
        "GIGABYTES_PER_SECOND",
        "ABSOLUTE",
    ]
    compound_operand_spec = dict(
        label=dict(type="str", required=True),
        name=dict(type="str", required=True),
        aggregate_function=dict(type="str", choices=aggregate_choices),
        unit=dict(type="str", choices=unit_choices),
    )
    return dict(
        label=dict(type="str", required=True),
        name=dict(type="str", required=True),
        aggregate_function=dict(type="str", choices=aggregate_choices),
        unit=dict(type="str", choices=unit_choices),
        thresholds=dict(
            type="list",
            elements="dict",
            options=dict(
                start_range=dict(type="float", required=True),
                end_range=dict(type="float", required=True),
                color=dict(type="str", required=True),
            ),
            obj=opsmgmt_sdk.Threshold,
        ),
        compound_metric=dict(
            type="dict",
            options=dict(
                operands=dict(
                    type="list",
                    elements="dict",
                    options=compound_operand_spec,
                    obj=opsmgmt_sdk.CompoundMetricOperand,
                ),
                formula=dict(type="str"),
            ),
            obj=opsmgmt_sdk.CompoundMetric,
        ),
    )


def _get_entity_type_choices():
    return [
        "VM",
        "CLUSTER",
        "HOST",
        "CONTAINER",
        "DISK",
        "VIRTUAL_DISK",
        "VCENTER_VM",
        "VCENTER_CLUSTER",
        "VCENTER_HOST",
        "VCENTER_DATASTORE",
        "ALERT",
        "EVENT",
        "AUDIT",
        "PLAYBOOK",
        "VOLUME_GROUPS",
        "CONFIG",
        "RECOVERY_PLAN_JOB",
        "CATEGORY",
        "VULNERABILITY",
        "STIG_STATS",
    ]


def _get_widget_template_choices():
    return [
        "CLUSTER_LICENSE_TABLE",
        "MULTICLUSTER_LICENSE_SUMMARY",
        "ALERTS_HISTOGRAM",
        "BLOCKS_SUMMARY",
        "IGNORE_TIME_WINDOW_TABLE",
        "CLUSTER_CPU_RUNWAY_CHART",
        "CLUSTER_MEMORY_RUNWAY_CHART",
        "CLUSTER_STORAGE_RUNWAY_CHART",
        "CLUSTER_INACTIVE_VM_TABLE",
        "CLUSTER_CONSTRAINED_VM_TABLE",
        "CLUSTER_OVERPROVISIONED_VM_TABLE",
        "CLUSTER_BULLY_VM_TABLE",
        "CLUSTER_POTENTIAL_CPU_RECLAIM",
        "CLUSTER_POTENTIAL_MEMORY_RECLAIM",
        "CLUSTER_POTENTIAL_STORAGE_RECLAIM",
        "VCENTER_BLOCKS_SUMMARY",
        "VCENTER_CPU_RUNWAY_CHART",
        "VCENTER_MEMORY_RUNWAY_CHART",
        "VCENTER_INACTIVE_VM_TABLE",
        "VCENTER_CONSTRAINED_VM_TABLE",
        "VCENTER_OVERPROVISIONED_VM_TABLE",
        "VCENTER_BULLY_VM_TABLE",
        "VCENTER_POTENTIAL_CPU_RECLAIM",
        "VCENTER_POTENTIAL_MEMORY_RECLAIM",
        "VCENTER_POTENTIAL_STORAGE_RECLAIM",
        "ACCOUNT_OVERVIEW",
        "ALERTS_TIMELINE",
        "ALERTS_COUNT",
        "ANOMALIES_COUNT",
        "IMPACTED_CLUSTER",
        "VM_EFFICIENCY",
        "CLUSTER_RUNWAY",
    ]


def _get_widget_config_spec():
    repeat_criteria_spec = dict(
        entity_type=dict(type="str", required=True, choices=_get_entity_type_choices()),
        repetition_rule=dict(type="str"),
    )
    return dict(
        entity_type=dict(type="str", choices=_get_entity_type_choices()),
        heading=dict(type="str"),
        description=dict(type="str"),
        fields=dict(
            type="list",
            elements="dict",
            options=_get_widget_field_spec(),
            obj=opsmgmt_sdk.WidgetField,
        ),
        type=dict(
            type="str",
            required=True,
            choices=[
                "BAR_CHART",
                "LINE_CHART",
                "HISTOGRAM",
                "DATA_TABLE",
                "CONFIG_SUMMARY",
                "METRIC_SUMMARY_TEXT",
                "METRIC_SUMMARY_CHART",
                "COUNT_SUMMARY",
                "TEXT",
                "STATS_SUMMARY",
                "PIE_CHART",
                "GEO_MAP",
                "ALERT_LIST",
            ],
        ),
        size=dict(type="str", required=True, choices=["SMALL", "LARGE", "FULLSPAN"]),
        repeat_criteria=dict(
            type="dict",
            options=repeat_criteria_spec,
            obj=opsmgmt_sdk.RepeatCriteria,
        ),
        data_criteria=dict(
            type="dict",
            options=_get_data_criteria_spec(),
            obj=opsmgmt_sdk.DataCriteria,
        ),
        time_filter=dict(type="str", choices=["CREATED_TIME", "LAST_OCCURRED_TIME"]),
        type_specific_configs=dict(
            type="list",
            elements="dict",
            options=_get_kv_pair_spec(),
            obj=opsmgmt_sdk.KVPair,
        ),
        widget_id=dict(type="str"),
    )


def _get_widget_template_spec():
    return dict(
        widget_template=dict(type="str", choices=_get_widget_template_choices()),
        data_criteria=dict(
            type="dict",
            options=_get_data_criteria_spec(),
            obj=opsmgmt_sdk.DataCriteria,
        ),
    )


def _get_widget_spec():
    return dict(
        widget_info=dict(
            type="dict",
            required=True,
            options=dict(
                widget_template=dict(
                    type="dict",
                    options=_get_widget_template_spec(),
                    obj=opsmgmt_sdk.WidgetTemplate,
                ),
                widget_config=dict(
                    type="dict",
                    options=_get_widget_config_spec(),
                    obj=opsmgmt_sdk.WidgetConfig,
                ),
            ),
            obj={
                "widget_template": opsmgmt_sdk.WidgetTemplate,
                "widget_config": opsmgmt_sdk.WidgetConfig,
            },
            mutually_exclusive=[("widget_template", "widget_config")],
        ),
    )


def _get_nested_layout_spec():
    """Nested grid layout containing widget-only nodes (one nesting level)."""
    widget_node_info_spec = dict(
        widget=dict(
            type="dict",
            options=_get_widget_spec(),
            obj=opsmgmt_sdk.Widget,
        ),
    )
    widget_node_spec = dict(
        node_info=dict(
            type="dict",
            options=widget_node_info_spec,
            obj={"widget": opsmgmt_sdk.Widget},
        ),
    )
    return dict(
        heading=dict(type="str"),
        type=dict(type="str", required=True, choices=["GRID_LAYOUT"]),
        bounds=dict(
            type="list",
            elements="dict",
            options=_get_bounds_spec(),
            obj=opsmgmt_sdk.Bounds,
        ),
        nodes=dict(
            type="list",
            elements="dict",
            options=widget_node_spec,
            obj=opsmgmt_sdk.Node,
        ),
    )


def _get_layout_spec():
    node_info_spec = dict(
        layout=dict(
            type="dict",
            options=_get_nested_layout_spec(),
            obj=opsmgmt_sdk.Layout,
        ),
        widget=dict(
            type="dict",
            options=_get_widget_spec(),
            obj=opsmgmt_sdk.Widget,
        ),
    )
    node_spec = dict(
        node_info=dict(
            type="dict",
            options=node_info_spec,
            obj={
                "layout": opsmgmt_sdk.Layout,
                "widget": opsmgmt_sdk.Widget,
            },
            mutually_exclusive=[("layout", "widget")],
        ),
    )
    return dict(
        heading=dict(type="str"),
        type=dict(type="str", required=True, choices=["GRID_LAYOUT"]),
        bounds=dict(
            type="list",
            elements="dict",
            options=_get_bounds_spec(),
            obj=opsmgmt_sdk.Bounds,
        ),
        nodes=dict(
            type="list",
            elements="dict",
            options=node_spec,
            obj=opsmgmt_sdk.Node,
        ),
    )


def _get_widget_relation_spec():
    return dict(
        parent_widget_id=dict(type="str"),
        child_widget_id=dict(type="str"),
        relation_mappings=dict(
            type="list",
            elements="dict",
            options=_get_kv_pair_spec(),
            obj=opsmgmt_sdk.KVPair,
        ),
    )


def get_module_spec():
    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        description=dict(type="str"),
        type=dict(
            type="str",
            choices=["COST", "PERFORMANCE", "SECURITY", "USAGE"],
            obj=opsmgmt_sdk.DashboardType,
        ),
        is_home_dashboard=dict(type="bool"),
        layout=dict(
            type="dict",
            options=_get_layout_spec(),
            obj=opsmgmt_sdk.Layout,
        ),
        widget_relations=dict(
            type="list",
            elements="dict",
            options=_get_widget_relation_spec(),
            obj=opsmgmt_sdk.WidgetRelation,
        ),
    )
    return module_args


def create_dashboard(module, result, api_instance):
    validate_required_params(module, ["name"])
    sg = SpecGenerator(module)
    default_spec = opsmgmt_sdk.Dashboard()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create dashboard spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_dashboard(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating dashboard",
        )
    result["ext_id"] = resp.data.ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    result["changed"] = True


def check_dashboard_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    for attr in READ_ONLY_ATTRIBUTES:
        old_spec.pop(attr, None)
        update_spec.pop(attr, None)
    return old_spec == update_spec


def update_dashboard(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    old_spec = get_dashboard(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json("Unable to fetch etag for updating dashboard", **result)
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update dashboard spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_dashboard_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    try:
        api_instance.update_dashboard_by_id(extId=ext_id, body=update_spec, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating dashboard",
        )
    resp = get_dashboard(module, api_instance, ext_id)
    result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_dashboard(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Dashboard with ext_id:{0} will be deleted.".format(ext_id)
        return

    current_spec = get_dashboard(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json("Unable to fetch etag for deleting dashboard", **result)
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_dashboard_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting dashboard",
        )
    if resp is not None and getattr(resp, "data", None) is not None:
        result["response"] = strip_internal_attributes(resp.data.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("name", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_opsmgmt_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_dashboard_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_dashboard(module, result, api_instance)
        else:
            create_dashboard(module, result, api_instance)
    else:
        delete_dashboard(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
