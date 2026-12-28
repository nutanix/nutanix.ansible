#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_create_or_validate_playbooks_v2
short_description: Create or validate a playbook in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to create or validate a playbook in Nutanix Prism Central.
    - Playbooks are part of the xplay feature.
    - When C(dryrun) is true, the playbook is validated without being created.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Playbook) -
      Required Roles: Intelligent Ops Admin, NCM Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will create or validate the playbook.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    dryrun:
        description:
            - When set to true, the operation runs in a dry-run mode to validate the playbook without creating it.
        type: bool
        required: false
        default: false
    name:
        description:
            - The name of the playbook.
        type: str
        required: true
    description:
        description:
            - The description of the playbook.
        type: str
        required: false
    is_enabled:
        description:
            - Flag to depict whether the playbook is enabled or not.
        type: bool
        required: false
    check_trigger_validity:
        description:
            - Flag to indicate if the trigger validity should be checked.
            - If true, the playbook will not be triggered if the trigger is invalid.
        type: bool
        required: false
    type:
        description:
            - The type of playbook.
        type: str
        choices:
            - AUTOPILOT
            - XPLAY
        required: false
    execution_user_metadata:
        description:
            - Metadata of the user who executes this playbook entity.
        type: dict
        required: true
        suboptions:
            owner_reference_id:
                description:
                    - A globally unique identifier that represents the owner of this resource.
                type: str
                required: false
            owner_user_name:
                description:
                    - The userName of the owner of this resource.
                type: str
                required: false
            project_reference_id:
                description:
                    - A globally unique identifier that represents the project this resource belongs to.
                type: str
                required: false
            project_name:
                description:
                    - The name of the project this resource belongs to.
                type: str
                required: false
            category_ids:
                description:
                    - A list of globally unique identifiers that represent all the categories the resource is associated with.
                type: list
                elements: str
                required: false
    creation_user_metadata:
        description:
            - Metadata of the user who created this playbook entity.
        type: dict
        required: false
        suboptions:
            owner_reference_id:
                description:
                    - A globally unique identifier that represents the owner of this resource.
                type: str
                required: false
            owner_user_name:
                description:
                    - The userName of the owner of this resource.
                type: str
                required: false
            project_reference_id:
                description:
                    - A globally unique identifier that represents the project this resource belongs to.
                type: str
                required: false
            project_name:
                description:
                    - The name of the project this resource belongs to.
                type: str
                required: false
            category_ids:
                description:
                    - A list of globally unique identifiers that represent all the categories the resource is associated with.
                type: list
                elements: str
                required: false
    triggers:
        description:
            - The list of triggers for the playbook.
            - Currently accepts only 1 trigger.
        type: list
        elements: dict
        required: true
        suboptions:
            display_name:
                description:
                    - The display name of the trigger.
                type: str
                required: false
            description:
                description:
                    - The description of the trigger.
                type: str
                required: false
            trigger_type_reference:
                description:
                    - Reference to the trigger type for this trigger.
                type: dict
                required: false
                suboptions:
                    ext_id:
                        description:
                            - The External ID of the referenced entity.
                        type: str
                        required: false
                    name:
                        description:
                            - The name of the referenced entity.
                        type: str
                        required: false
                    type:
                        description:
                            - The type of the referenced entity.
                        type: str
                        required: false
                    reference_domain:
                        description:
                            - The domain of the referenced entity.
                        type: str
                        required: false
            input_parameters:
                description:
                    - The list of input parameters for the trigger.
                type: list
                elements: dict
                required: false
                suboptions:
                    name:
                        description:
                            - The name of the key value pair.
                        type: str
                        required: false
                    value:
                        description:
                            - The value of the key value pair.
                        type: str
                        required: false
    actions:
        description:
            - Ordered list of the actions to execute in this playbook.
        type: list
        elements: dict
        required: true
        suboptions:
            should_continue_on_failure:
                description:
                    - Flag to indicate if execution should continue when this action fails.
                type: bool
                required: false
            max_retries:
                description:
                    - The maximum number of retries for the action.
                type: int
                required: false
            child_action_ext_ids:
                description:
                    - The list of External IDs of the child actions.
                type: list
                elements: str
                required: false
            action_payload:
                description:
                    - The action template payload for this action.
                type: dict
                required: false
                suboptions:
                    display_name:
                        description:
                            - The display name of the action template.
                        type: str
                        required: false
                    description:
                        description:
                            - The description of the action template.
                        type: str
                        required: false
                    is_system_generated:
                        description:
                            - The flag to indicate if the action template is system generated.
                        type: bool
                        required: false
                    is_enabled:
                        description:
                            - Flag to depict whether the action template is enabled or not.
                        type: bool
                        required: false
                    is_hidden:
                        description:
                            - Flag to depict whether the action template is hidden or not.
                        type: bool
                        required: false
                    labels:
                        description:
                            - The list of labels for the action template.
                        type: list
                        elements: str
                        required: false
                    action_type_reference:
                        description:
                            - Reference to the action type for this action template.
                        type: dict
                        required: false
                        suboptions:
                            ext_id:
                                description:
                                    - The External ID of the referenced entity.
                                type: str
                                required: false
                            name:
                                description:
                                    - The name of the referenced entity.
                                type: str
                                required: false
                            type:
                                description:
                                    - The type of the referenced entity.
                                type: str
                                required: false
                            reference_domain:
                                description:
                                    - The domain of the referenced entity.
                                type: str
                                required: false
                    input_parameters:
                        description:
                            - The list of input parameters for the action template.
                        type: list
                        elements: dict
                        required: false
                        suboptions:
                            name:
                                description:
                                    - The name of the key value pair.
                                type: str
                                required: false
                            value:
                                description:
                                    - The value of the key value pair.
                                type: str
                                required: false
    post_execution_actions:
        description:
            - The list of actions to be executed conditionally after the regular action flow has finished execution.
        type: list
        elements: dict
        required: false
        suboptions:
            action:
                description:
                    - The action to be executed after the regular action flow.
                type: dict
                required: false
                suboptions:
                    should_continue_on_failure:
                        description:
                            - Flag to indicate if execution should continue when this action fails.
                        type: bool
                        required: false
                    max_retries:
                        description:
                            - The maximum number of retries for the action.
                        type: int
                        required: false
                    child_action_ext_ids:
                        description:
                            - The list of External IDs of the child actions.
                        type: list
                        elements: str
                        required: false
                    action_payload:
                        description:
                            - The action template payload for this action.
                        type: dict
                        required: false
                        suboptions:
                            display_name:
                                description:
                                    - The display name of the action template.
                                type: str
                                required: false
                            description:
                                description:
                                    - The description of the action template.
                                type: str
                                required: false
                            is_system_generated:
                                description:
                                    - The flag to indicate if the action template is system generated.
                                type: bool
                                required: false
                            is_enabled:
                                description:
                                    - Flag to depict whether the action template is enabled or not.
                                type: bool
                                required: false
                            is_hidden:
                                description:
                                    - Flag to depict whether the action template is hidden or not.
                                type: bool
                                required: false
                            labels:
                                description:
                                    - The list of labels for the action template.
                                type: list
                                elements: str
                                required: false
                            action_type_reference:
                                description:
                                    - Reference to the action type for this action template.
                                type: dict
                                required: false
                                suboptions:
                                    ext_id:
                                        description:
                                            - The External ID of the referenced entity.
                                        type: str
                                        required: false
                                    name:
                                        description:
                                            - The name of the referenced entity.
                                        type: str
                                        required: false
                                    type:
                                        description:
                                            - The type of the referenced entity.
                                        type: str
                                        required: false
                                    reference_domain:
                                        description:
                                            - The domain of the referenced entity.
                                        type: str
                                        required: false
                            input_parameters:
                                description:
                                    - The list of input parameters for the action template.
                                type: list
                                elements: dict
                                required: false
                                suboptions:
                                    name:
                                        description:
                                            - The name of the key value pair.
                                        type: str
                                        required: false
                                    value:
                                        description:
                                            - The value of the key value pair.
                                        type: str
                                        required: false
    auto_pilot_params:
        description:
            - Parameters required for autoPilot enabled playbook.
        type: dict
        required: false
        suboptions:
            entity_type:
                description:
                    - The entity type for the autoPilot parameters.
                type: str
                required: false
            entity_info:
                description:
                    - The entity information for the autoPilot parameters.
                type: str
                required: false
            metric_name:
                description:
                    - The name of the metric for the autoPilot parameters.
                type: str
                required: false
            monitor_duration_in_mins:
                description:
                    - The monitoring duration in minutes for the autoPilot parameters.
                type: int
                required: false
            max_retry_count:
                description:
                    - The maximum retry count for the autoPilot parameters.
                type: int
                required: false
            min_threshold:
                description:
                    - The minimum threshold for the autoPilot parameters.
                type: float
                required: false
            max_threshold:
                description:
                    - The maximum threshold for the autoPilot parameters.
                type: float
                required: false
            should_approve_for_retry:
                description:
                    - Flag to indicate if approval is required for retry.
                type: bool
                required: false
    wait:
        description:
            - Wait for the task to complete.
        type: bool
        required: false
        default: true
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
- name: Create playbook
  nutanix.ncp.ntnx_create_or_validate_playbooks_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "playbook_ansible"
    description: "Playbook created by Ansible"
    is_enabled: true
    check_trigger_validity: true
    type: XPLAY
    execution_user_metadata:
      owner_reference_id: "89798789-1234-1111-2222-6788222f17b8"
    triggers:
      - display_name: "manual_trigger"
        description: "Manual trigger for the playbook"
        trigger_type_reference:
          ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    actions:
      - should_continue_on_failure: false
        max_retries: 1
        action_payload:
          display_name: "email_action"
          action_type_reference:
            ext_id: "b2c3d4e5-0000-1111-2222-333344445555"
          input_parameters:
            - name: "recipient"
              value: "admin@example.com"
  register: result
  ignore_errors: true

- name: Validate playbook using dry-run
  nutanix.ncp.ntnx_create_or_validate_playbooks_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    dryrun: true
    name: "playbook_ansible_validate"
    description: "Playbook validated by Ansible"
    is_enabled: true
    type: XPLAY
    execution_user_metadata:
      owner_reference_id: "89798789-1234-1111-2222-6788222f17b8"
    triggers:
      - display_name: "manual_trigger"
        trigger_type_reference:
          ext_id: "a1b2c3d4-0000-1111-2222-333344445555"
    actions:
      - should_continue_on_failure: false
        action_payload:
          display_name: "email_action"
          action_type_reference:
            ext_id: "b2c3d4e5-0000-1111-2222-333344445555"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating or validating the playbook.
    - If C(wait) is true, it will contain the final task payload after completion.
    - If C(wait) is false, it will contain the initial task details.
    - When C(dryrun) is true, it will contain the dry-run validation result.
  returned: always
  type: dict
  sample:
    {
      "ext_id": "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
    }

task_ext_id:
  description:
    - The external ID of the task.
  returned: when the action is asynchronous
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
  description:
    - The external ID of the created playbook.
  returned: when the playbook is created and resolved from the task
  type: str
  sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: true

skipped:
  description: This indicates whether the task was skipped
  returned: when the module is run in check mode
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
  returned: When there is an error or in check mode operation
  type: str
  sample: "Api Exception raised while creating or validating playbook"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.devops.api_client import get_playbooks_api_instance  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_devops_py_client as devops_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as devops_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    metadata_spec = dict(
        owner_reference_id=dict(type="str", required=False),
        owner_user_name=dict(type="str", required=False),
        project_reference_id=dict(type="str", required=False),
        project_name=dict(type="str", required=False),
        category_ids=dict(type="list", elements="str", required=False),
    )

    entity_reference_spec = dict(
        ext_id=dict(type="str", required=False),
        name=dict(type="str", required=False),
        type=dict(type="str", required=False),
        reference_domain=dict(type="str", required=False),
    )

    kv_string_pair_spec = dict(
        name=dict(type="str", required=False),
        value=dict(type="str", required=False),
    )

    trigger_spec = dict(
        display_name=dict(type="str", required=False),
        description=dict(type="str", required=False),
        trigger_type_reference=dict(
            type="dict",
            options=entity_reference_spec,
            required=False,
            obj=devops_sdk.EntityReference,
        ),
        input_parameters=dict(
            type="list",
            elements="dict",
            options=kv_string_pair_spec,
            required=False,
            obj=devops_sdk.KVStringPair,
        ),
    )

    action_template_spec = dict(
        display_name=dict(type="str", required=False),
        description=dict(type="str", required=False),
        is_system_generated=dict(type="bool", required=False),
        is_enabled=dict(type="bool", required=False),
        is_hidden=dict(type="bool", required=False),
        labels=dict(type="list", elements="str", required=False),
        action_type_reference=dict(
            type="dict",
            options=entity_reference_spec,
            required=False,
            obj=devops_sdk.EntityReference,
        ),
        input_parameters=dict(
            type="list",
            elements="dict",
            options=kv_string_pair_spec,
            required=False,
            obj=devops_sdk.KVStringPair,
        ),
    )

    action_spec = dict(
        should_continue_on_failure=dict(type="bool", required=False),
        max_retries=dict(type="int", required=False),
        child_action_ext_ids=dict(type="list", elements="str", required=False),
        action_payload=dict(
            type="dict",
            options=action_template_spec,
            required=False,
            obj=devops_sdk.ActionTemplate,
        ),
    )

    post_action_spec = dict(
        action=dict(
            type="dict",
            options=action_spec,
            required=False,
            obj=devops_sdk.Action,
        ),
    )

    auto_pilot_params_spec = dict(
        entity_type=dict(type="str", required=False),
        entity_info=dict(type="str", required=False),
        metric_name=dict(type="str", required=False),
        monitor_duration_in_mins=dict(type="int", required=False),
        max_retry_count=dict(type="int", required=False),
        min_threshold=dict(type="float", required=False),
        max_threshold=dict(type="float", required=False),
        should_approve_for_retry=dict(type="bool", required=False),
    )

    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        dryrun=dict(type="bool", default=False),
        name=dict(type="str", required=True),
        description=dict(type="str"),
        is_enabled=dict(type="bool"),
        check_trigger_validity=dict(type="bool"),
        type=dict(
            type="str",
            choices=["AUTOPILOT", "XPLAY"],
            obj=devops_sdk.PlaybookType,
        ),
        execution_user_metadata=dict(
            type="dict",
            options=metadata_spec,
            required=True,
            obj=devops_sdk.Metadata,
        ),
        creation_user_metadata=dict(
            type="dict",
            options=metadata_spec,
            obj=devops_sdk.Metadata,
        ),
        triggers=dict(
            type="list",
            elements="dict",
            options=trigger_spec,
            required=True,
            obj=devops_sdk.Trigger,
        ),
        actions=dict(
            type="list",
            elements="dict",
            options=action_spec,
            required=True,
            obj=devops_sdk.Action,
        ),
        post_execution_actions=dict(
            type="list",
            elements="dict",
            options=post_action_spec,
            obj=devops_sdk.PostAction,
        ),
        auto_pilot_params=dict(
            type="dict",
            options=auto_pilot_params_spec,
            obj=devops_sdk.AutoPilotParams,
        ),
    )
    return module_args


def create_or_validate_playbooks(module, result, api_instance):
    validate_required_params(
        module, ["name", "execution_user_metadata", "triggers", "actions"]
    )
    sg = SpecGenerator(module)
    default_spec = devops_sdk.Playbook()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create or validate playbook spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        result["skipped"] = True
        result["msg"] = "Playbook will be created or validated."
        return

    dryrun = module.params.get("dryrun")
    resp = None
    try:
        resp = api_instance.create_or_validate_playbooks(body=spec, _dryrun=dryrun)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating or validating playbook",
        )
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    task_ext_id = getattr(resp.data, "ext_id", None)
    if task_ext_id:
        result["task_ext_id"] = task_ext_id
        if module.params.get("wait"):
            task_status = wait_for_completion(module, task_ext_id)
            result["response"] = strip_internal_attributes(task_status.to_dict())
            ext_id = get_entity_ext_id_from_task(
                task_status, rel=TASK_CONSTANTS.RelEntityType.PLAYBOOK
            )
            if ext_id:
                result["ext_id"] = ext_id
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_devops_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_playbooks_api_instance(module)
    create_or_validate_playbooks(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
