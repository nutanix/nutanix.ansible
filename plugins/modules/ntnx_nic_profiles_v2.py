#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_nic_profiles_v2
short_description: Create, Update, Delete NIC profiles in Nutanix Prism Central
version_added: 2.7.0
description:
  - This module allows you to create, update, and delete NIC profiles in Nutanix Prism Central.
  - Project sharing is managed via C(shared_with_projects).
  - Use ntnx_nic_profiles_association_v2 module to associate or disassociate host NICs.
  - This module uses PC v4 APIs based SDKs
options:
  state:
    description:
      - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will create the NIC profile.
      - If C(state) is set to C(present) and C(ext_id) is provided then the operation will update the NIC profile.
      - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will delete the NIC profile.
    type: str
    required: false
    choices:
      - present
      - absent
    default: present
  ext_id:
    description:
      - External ID of the NIC profile.
      - Required for update and delete operations.
    type: str
    required: false
  project_ext_id:
    description:
      - External ID of the owning project.
      - Supported on create only; updating C(project_ext_id) is not supported.
    type: str
    required: false
  name:
    description:
      - Name of the NIC profile.
      - Required for create and update operations.
    type: str
    required: false
  description:
    description:
      - Description of the NIC profile.
    type: str
    required: false
  capability_config:
    description:
      - Capability specification of the NIC profile.
      - Required for create and update operations.
    type: dict
    required: false
    suboptions:
      capability_type:
        description:
          - Capability type for the NIC profile.
        type: str
        choices:
          - SRIOV
          - DP_OFFLOAD
        required: true
  nic_family:
    description:
      - Specification for a specific device family of Host NIC.
      - The given string must be in the format vendor_id:device_id.
      - Required for create and update operations.
    type: str
    required: false
  metadata:
    description:
      - Metadata associated with the NIC profile resource.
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
  shared_with_projects:
    description:
      - List of project external IDs to share the NIC profile with.
      - Projects not in the list will be unshared during update.
      - During create operations, this parameter requires C(wait) to be C(true) (default). If C(wait) is set to C(false), this parameter will be ignored.
    type: list
    elements: str
notes:
  - >-
    This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
  - >-
    B(Create a NIC profile) -
    Required Roles: Account Owner, Administrator, Prism Admin, Super Admin
  - >-
    B(Update a NIC profile) -
    Required Roles: Account Owner, Administrator, Prism Admin, Super Admin
  - >-
    B(Delete a NIC profile) -
    Required Roles: Account Owner, Administrator, Prism Admin, Super Admin
  - >-
    B(Share a NIC profile with a project) -
    Required Roles: Account Owner, Administrator, Prism Admin, Super Admin
  - >-
    B(Unshare a NIC profile from a project) -
    Required Roles: Account Owner, Administrator, Prism Admin, Super Admin
  - "Ref: U(https://developers.nutanix.com/api-reference?namespace=networking)"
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
- name: Create NIC profile
  nutanix.ncp.ntnx_nic_profiles_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "nic_profile_sriov"
    description: "SRIOV profile for host NICs"
    capability_config:
      capability_type: "SRIOV"
    nic_family: "15b3:101d"
  register: result
  ignore_errors: true

- name: Update NIC profile
  nutanix.ncp.ntnx_nic_profiles_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "ad2c7c4e-4694-4c95-82f4-eadc761a4d17"
    name: "nic_profile_sriov_updated"
    description: "Updated NIC profile description"
  register: result
  ignore_errors: true

- name: Share NIC profile with projects
  nutanix.ncp.ntnx_nic_profiles_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "ad2c7c4e-4694-4c95-82f4-eadc761a4d17"
    shared_with_projects:
      - "83083083-0000-0000-0000-000000000000"
      - "11111111-1111-1111-1111-111111111111"
  register: result
  ignore_errors: true

- name: Unshare NIC profile from all projects
  nutanix.ncp.ntnx_nic_profiles_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "ad2c7c4e-4694-4c95-82f4-eadc761a4d17"
    shared_with_projects: []
  register: result
  ignore_errors: true

- name: Delete NIC profile
  nutanix.ncp.ntnx_nic_profiles_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "ad2c7c4e-4694-4c95-82f4-eadc761a4d17"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting NIC profiles.
    - If the operation is create or update and C(wait) is true, it will return the NIC profile details.
    - If the operation is create or update and C(wait) is false, it will return the task details.
    - If the operation is delete, it will return the task details.
  returned: always
  type: dict
  sample:
    {
      "capability_config": {
          "capability_type": "SRIOV"
      },
      "description": "First NIC profile created by ansible",
      "ext_id": "e65b1146-eb8c-4420-81b4-d75e2ac8f0f4",
      "host_nic_references": null,
      "links": null,
      "metadata": {
          "category_ids": null,
          "owner_reference_id": "00000000-0000-0000-0000-000000000000",
          "owner_user_name": "admin",
          "project_name": "_internal",
          "project_reference_id": "00000000-0000-0000-0000-000000000000"
      },
      "name": "nic_profile_ansible_GSPVxekSKefu_first",
      "nic_family": "15b3:101d",
      "operating_mode": "ETHERNET",
      "owner_type": "USER",
      "project_ext_id": "00000000-0000-0000-0000-000000000000",
      "shared_with_projects": null,
      "tenant_id": null
    }
task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:15cb540e-df8d-41d7-807c-d39fdd253e81"
ext_id:
  description:
    - The external ID of the NIC profile.
  returned: always
  type: str
  sample: "3adb2f67-8ba3-49a8-b907-7c865671f744"
changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false
skipped:
  description: This indicates whether the task was skipped
  returned: when module is idempotent
  type: bool
  sample: false
msg:
  description: This indicates the message if any message occurred
  returned: When there is an error, module is idempotent or check mode (in delete operation)
  type: str
  sample: "Nothing to change."
error:
  description: This indicates the error message if any error occurred
  returned: When an error occurs
  type: str
failed:
  description: Indicates if the operation failed.
  type: bool
  returned: always
  sample: false
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.network.api_client import (  # noqa: E402
    get_etag,
    get_nic_profiles_api_instance,
)
from ..module_utils.v4.network.helpers import get_nic_profile  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    get_task_ext_id_from_response,
    raise_api_exception,
    raise_unsupported_update_fields,
    reconcile_sharing,
    strip_internal_attributes,
)

SDK_IMP_ERROR = None
try:
    import ntnx_networking_py_client as networking_sdk  # noqa: E402
except ImportError:
    from ..module_utils.v4.sdk_mock import mock_sdk as networking_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    capability_config_spec = dict(
        capability_type=dict(
            type="str",
            choices=["SRIOV", "DP_OFFLOAD"],
            obj=networking_sdk.CapabilityType,
            required=True,
        ),
    )

    metadata_spec = dict(
        owner_reference_id=dict(type="str", required=False),
        owner_user_name=dict(type="str", required=False),
        project_reference_id=dict(type="str", required=False),
        project_name=dict(type="str", required=False),
        category_ids=dict(type="list", elements="str", required=False),
    )

    module_args = dict(
        ext_id=dict(type="str", required=False),
        project_ext_id=dict(type="str", required=False),
        name=dict(type="str", required=False),
        description=dict(type="str", required=False),
        capability_config=dict(
            type="dict",
            options=capability_config_spec,
            obj=networking_sdk.CapabilityConfig,
            required=False,
        ),
        nic_family=dict(type="str", required=False),
        metadata=dict(
            type="dict",
            options=metadata_spec,
            obj=networking_sdk.Metadata,
            required=False,
        ),
        shared_with_projects=dict(type="list", elements="str"),
    )
    return module_args


def check_for_idempotency(old_spec_dict, update_spec_dict):
    old_spec_dict = strip_internal_attributes(old_spec_dict)
    update_spec_dict = strip_internal_attributes(update_spec_dict)
    return old_spec_dict == update_spec_dict


def _get_etag_for_sharing(module, nic_profile):
    etag = get_etag(data=nic_profile)
    if not etag:
        module.fail_json(msg="Unable to fetch etag for NIC profile sharing operation")
    return etag


def _share_nic_profile_with_project(module, nic_profiles, ext_id, project_ext_id):
    nic_profile = get_nic_profile(module, nic_profiles, ext_id)
    etag = _get_etag_for_sharing(module, nic_profile)
    try:
        project_ref = networking_sdk.ProjectReference()
        project_ref.project_ext_id = project_ext_id
        resp = nic_profiles.share_nic_profile_by_id(
            extId=ext_id, body=project_ref, if_match=etag
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while sharing NIC profile with project {0}".format(
                project_ext_id
            ),
        )
    task_ext_id = get_task_ext_id_from_response(resp)
    wait_for_completion(module, task_ext_id)


def _unshare_nic_profile_from_project(module, nic_profiles, ext_id, project_ext_id):
    nic_profile = get_nic_profile(module, nic_profiles, ext_id)
    etag = _get_etag_for_sharing(module, nic_profile)
    try:
        project_ref = networking_sdk.ProjectReference()
        project_ref.project_ext_id = project_ext_id
        resp = nic_profiles.unshare_nic_profile_by_id(
            extId=ext_id, body=project_ref, if_match=etag
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while unsharing NIC profile from project {0}".format(
                project_ext_id
            ),
        )
    task_ext_id = get_task_ext_id_from_response(resp)
    wait_for_completion(module, task_ext_id)


def _reconcile_sharing(module, nic_profiles, ext_id, shared_with_projects):
    """Drive the NIC profile's project sharing towards the desired state.

    Delegates to the shared ``reconcile_sharing`` helper, which diffs once and
    applies each share/unshare one by one; every call blocks on its task via
    ``wait_for_completion``, so a single pass reaches the desired state.
    """

    def read_current(current_module, current_ext_id):
        return get_nic_profile(current_module, nic_profiles, current_ext_id)

    return reconcile_sharing(
        module=module,
        api_instance=nic_profiles,
        ext_id=ext_id,
        read_fn=read_current,
        share_fn=_share_nic_profile_with_project,
        unshare_fn=_unshare_nic_profile_from_project,
        shared_with_projects=shared_with_projects,
        resource_label="NIC profile",
    )


def create_nic_profile(module, nic_profiles, result):
    shared_with_projects = module.params.pop("shared_with_projects", None)

    sg = SpecGenerator(module)
    default_spec = networking_sdk.NicProfile()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create NIC profile Spec", **result)

    if module.check_mode:
        response = strip_internal_attributes(spec.to_dict())
        # shared_with_projects is applied via a separate share API (not the create
        # body), so it is popped before spec generation. Reflect the requested
        # value here so check mode does not mislead about the resulting sharing.
        if shared_with_projects is not None:
            response["shared_with_projects"] = shared_with_projects
        result["response"] = response
        return

    resp = None
    try:
        resp = nic_profiles.create_nic_profile(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating NIC profile",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
        ext_id = get_entity_ext_id_from_task(
            resp, rel=TASK_CONSTANTS.RelEntityType.NIC_PROFILE
        )
        if ext_id:
            result["ext_id"] = ext_id
            if shared_with_projects:
                _reconcile_sharing(module, nic_profiles, ext_id, shared_with_projects)
            resp = get_nic_profile(module, nic_profiles, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def update_nic_profile(module, nic_profiles, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    shared_with_projects = module.params.pop("shared_with_projects", None)

    current_spec = get_nic_profile(module, nic_profiles, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating NIC profile", **result
        )

    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update NIC profile Spec", **result)

    raise_unsupported_update_fields(
        module, current_spec, update_spec, ["project_ext_id"]
    )

    if module.check_mode:
        response = strip_internal_attributes(update_spec.to_dict())
        # shared_with_projects is reconciled via a separate share API, so it is
        # popped before spec generation and update_spec still carries the current
        # value. Reflect the requested value so check mode shows the intended
        # sharing rather than the existing one.
        if shared_with_projects is not None:
            response["shared_with_projects"] = shared_with_projects
        result["response"] = response
        return

    spec_changed = not check_for_idempotency(
        current_spec.to_dict(), update_spec.to_dict()
    )
    sharing_changed = False
    if shared_with_projects is not None:
        sharing_changed = _reconcile_sharing(
            module, nic_profiles, ext_id, shared_with_projects
        )

    if not spec_changed and not sharing_changed:
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    if spec_changed:
        # Share/unshare updates the resource etag; refresh before the body update.
        if sharing_changed:
            etag = get_etag(data=get_nic_profile(module, nic_profiles, ext_id))
            if not etag:
                return module.fail_json(
                    "Unable to fetch etag for updating NIC profile", **result
                )
        kwargs = {"if_match": etag}
        resp = None
        try:
            resp = nic_profiles.update_nic_profile_by_id(
                extId=ext_id, body=update_spec, **kwargs
            )
        except Exception as e:
            raise_api_exception(
                module=module,
                exception=e,
                msg="Api Exception raised while updating NIC profile",
            )

        task_ext_id = resp.data.ext_id
        result["task_ext_id"] = task_ext_id
        result["response"] = strip_internal_attributes(resp.data.to_dict())
        if task_ext_id and module.params.get("wait"):
            wait_for_completion(module, task_ext_id)
            resp = get_nic_profile(module, nic_profiles, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
    elif sharing_changed:
        resp = get_nic_profile(module, nic_profiles, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())

    result["changed"] = True


def delete_nic_profile(module, nic_profiles, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "NIC profile with ext_id:{0} will be deleted.".format(ext_id)
        return

    resp = None
    try:
        resp = nic_profiles.delete_nic_profile_by_id(extId=ext_id)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting NIC profile",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "present", ("ext_id", "name"), True),
            ("state", "present", ("ext_id", "capability_config"), True),
            ("state", "present", ("ext_id", "nic_family"), True),
            ("state", "absent", ("ext_id",)),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_networking_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    state = module.params.get("state")
    nic_profiles = get_nic_profiles_api_instance(module)

    if state == "present":
        if module.params.get("ext_id"):
            update_nic_profile(module, nic_profiles, result)
        else:
            create_nic_profile(module, nic_profiles, result)
    else:
        delete_nic_profile(module, nic_profiles, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
