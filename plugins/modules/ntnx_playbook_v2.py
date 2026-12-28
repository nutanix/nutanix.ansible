#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_playbook_v2
short_description: Update or delete playbooks in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to update and delete playbooks in Nutanix Prism Central.
    - Playbooks are part of the xplay feature.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Update a Playbook) -
      Required Roles: Aiops Full Access With Share, Aiops Full Access Without Share, Intelligent Ops Admin, NCM Admin
    - >-
      B(Delete a Playbook) -
      Required Roles: Intelligent Ops Admin, NCM Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=devops)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will update the playbook.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will delete the playbook.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The External ID of the playbook.
            - Required for update and delete operations.
        type: str
        required: false
    name:
        description:
            - The name of the playbook.
        type: str
        required: false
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
            - Required for update operation.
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
        required: false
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
- name: Update playbook
  nutanix.ncp.ntnx_playbook_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
    name: "playbook_ansible_updated"
    description: "Updated playbook description"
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

- name: Delete playbook
  nutanix.ncp.ntnx_playbook_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for updating or deleting the playbook.
    - If C(wait) is true and the operation is Update, it will contain the playbook details.
    - If C(wait) is false or the operation is Delete, it will contain the task details.
  returned: always
  type: dict
  sample:
    {
      "actions": [
        {
          "action_payload": {
            "action_type_reference": {
              "ext_id": "b2c3d4e5-0000-1111-2222-333344445555",
              "name": "Send Email",
              "type": "ACTION_TYPE"
            },
            "display_name": "email_action",
            "input_parameters": [
              {
                "name": "recipient",
                "value": "admin@example.com"
              }
            ],
            "is_enabled": true
          },
          "ext_id": "c3d4e5f6-0000-1111-2222-333344445555",
          "max_retries": 1,
          "should_continue_on_failure": false
        }
      ],
      "check_trigger_validity": true,
      "description": "Updated playbook description",
      "ext_id": "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0",
      "is_enabled": true,
      "is_valid": true,
      "name": "playbook_ansible_updated",
      "triggers": [
        {
          "display_name": "manual_trigger",
          "ext_id": "d4e5f6a7-0000-1111-2222-333344445555",
          "trigger_type_reference": {
            "ext_id": "a1b2c3d4-0000-1111-2222-333344445555"
          }
        }
      ],
      "type": "XPLAY"
    }

task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
  description:
    - The external ID of the playbook.
  returned: always
  type: str
  sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"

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
  returned: When there is an error, module is idempotent or check mode
  type: str
  sample: "Playbook with ext_id:7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0 will be deleted."
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.devops.api_client import (  # noqa: E402
    get_etag,
    get_playbooks_api_instance,
)
from ..module_utils.v4.devops.helpers import get_playbook  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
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
        ext_id=dict(type="str"),
        name=dict(type="str"),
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
            obj=devops_sdk.Trigger,
        ),
        actions=dict(
            type="list",
            elements="dict",
            options=action_spec,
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


def check_playbook_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_playbook(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    validate_required_params(module, ["execution_user_metadata"])
    old_spec = get_playbook(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json("Unable to fetch etag for updating playbook", **result)
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update playbook spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_playbook_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_playbook_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating playbook",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_playbook(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_playbook(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Playbook with ext_id:{0} will be deleted.".format(ext_id)
        return

    current_spec = get_playbook(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json("Unable to fetch etag for deleting playbook", **result)
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_playbook_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting playbook",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id, True)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "present", ("ext_id",)),
            ("state", "absent", ("ext_id",)),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_devops_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_playbooks_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        update_playbook(module, result, api_instance)
    else:
        delete_playbook(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
