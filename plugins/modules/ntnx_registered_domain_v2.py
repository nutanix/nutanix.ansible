#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_registered_domain_v2
short_description: Create, Update, Delete registered domains in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create, update, and delete registered domains in Nutanix Prism Central.
    - A registered domain represents a Prism Central (or Nutanix Kubernetes Platform) domain registered with Nutanix Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
      The required roles depend on the operation being performed.
    - >-
      B(Create a registered domain) -
      Required Roles: Internal Super Admin, Nutanix Central Admin, Super Admin
    - >-
      B(Update a registered domain) -
      Required Roles: Internal Super Admin, Nutanix Central Admin, Super Admin
    - >-
      B(Delete a registered domain) -
      Required Roles: Internal Super Admin, Nutanix Central Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multidomain)"
options:
    state:
        description:
            - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be to create a registered domain.
            - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be to update the registered domain.
            - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be to delete the registered domain.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - External identifier of the registered domain.
            - Required for update and delete operations.
        type: str
    name:
        description:
            - Name of the registered domain.
            - Required for create operation.
        type: str
    dns_name:
        description:
            - DNS name of the registered domain.
        type: str
    fqdn:
        description:
            - Fully qualified domain name of the registered domain.
        type: str
    location_ext_id:
        description:
            - The External ID of the location of the domain.
        type: str
    domain_ext_id:
        description:
            - The external ID of the domain.
            - Required for create operation.
        type: str
    registration_state:
        description:
            - Indicates the state of domain registration.
        type: str
        choices:
            - UNREGISTERED
            - REGISTERING
            - REGISTERED
            - UNREGISTERING
            - REGISTRATION_ERROR
            - UNREGISTRATION_ERROR
            - DRAFT
    platform_data:
        description:
            - Platform data for the domain.
        type: dict
        suboptions:
            connectivity_status:
                description:
                    - Domain connectivity status.
                type: str
            cluster_count:
                description:
                    - Number of clusters in the domain.
                type: int
            pc_version:
                description:
                    - PC Version of the domain.
                type: str
    api_credential_status:
        description:
            - API credentials status.
        type: str
        choices:
            - VALID
            - NEAR_EXPIRY
            - EXPIRED
    credential_issuer:
        description:
            - The entity that issued the credentials for the domain to use as authentication for Nutanix central communication.
        type: str
    type:
        description:
            - The product type of the registered domain.
            - Required for create operation.
        type: str
        choices:
            - PC
            - NKP
    tunnel:
        description:
            - Contains details about the tunnel used for the domain.
        type: dict
        suboptions:
            provider:
                description:
                    - List of tunnel providers for the domain.
                type: str
                choices:
                    - IKAT
            endpoint:
                description:
                    - Tunnel endpoint for connectivity.
                    - Prism Central make use of this endpoint to reach tunnel.
                type: str
    registration_config:
        description:
            - Configuration information for the domain registration.
        type: dict
        suboptions:
            domain_ext_id:
                description:
                    - Unique identifier for the Prism Central.
                type: str
            target_url:
                description:
                    - Prism Central should use this URL to communicate with Nutanix Central.
                type: str
            credentials:
                description:
                    - Contains details about credentials to be used by the registered domain (i.e. Prism Central) to talk to Nutanix Central.
                type: dict
                suboptions:
                    api_key:
                        description:
                            - API key which is used by Prism Central as authentication for Nutanix Central communication.
                        type: str
                        required: true
                    key_id:
                        description:
                            - This is used by Prism Central to form authentication token for Nutanix Central communication.
                        type: str
                        required: true
            tenant_ext_id:
                description:
                    - The External ID of the tenant.
                type: str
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
- name: Create a registered domain
  nutanix.ncp.ntnx_registered_domain_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "registered_domain_ansible"
    type: "PC"
    domain_ext_id: "3cfd93d1-c1f9-4c92-805a-a6d4453b320f"
    dns_name: "pc.example.com"
    fqdn: "pc.example.com"
    location_ext_id: "8a114757-9f16-47a2-b172-2626943f7452"
    registration_state: "REGISTERED"
    api_credential_status: "VALID"
    platform_data:
      connectivity_status: "CONNECTED"
      cluster_count: 1
      pc_version: "7.5"
    credential_issuer: "https://nutanix-central.example.com/issuer"
    tunnel:
      provider: "IKAT"
      endpoint: "https://tunnel.example.com/endpoint"
    registration_config:
      domain_ext_id: "27590a0b-5f58-4f90-a08b-cccbd4833208"
      target_url: "https://nutanix-central.example.com"
      tenant_ext_id: "3297620d-e07f-49e7-85aa-a81208eb1fe9"
      credentials:
        api_key: "example-api-key"
        key_id: "a8b23a49-e874-483d-85df-71782f4e0d75"
  register: result

- name: Update a registered domain
  nutanix.ncp.ntnx_registered_domain_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"
    name: "registered_domain_ansible_updated"
    type: "PC"
    domain_ext_id: "3cfd93d1-c1f9-4c92-805a-a6d4453b320f"
    dns_name: "pc-updated.example.com"
  register: result

- name: Delete a registered domain
  nutanix.ncp.ntnx_registered_domain_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting registered domain.
        - If C(wait) is true and the operation is Create or Update, it will contain the registered domain details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "api_credential_status": "VALID",
            "created_by": "admin",
            "credential_issuer": "https://nutanix-central.example.com/issuer",
            "dns_name": "pc.example.com",
            "domain_ext_id": "3cfd93d1-c1f9-4c92-805a-a6d4453b320f",
            "ext_id": "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e",
            "fqdn": "pc.example.com",
            "links": null,
            "location_ext_id": "8a114757-9f16-47a2-b172-2626943f7452",
            "name": "registered_domain_ansible",
            "platform_data": null,
            "registered_time": "2027-01-01T00:00:00+00:00",
            "registration_config": null,
            "registration_state": "REGISTERED",
            "tenant_id": null,
            "tunnel": null,
            "type": "PC"
        }

task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
    description:
        - The external ID of the registered domain.
    returned: always
    type: str
    sample: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"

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
    returned: When there is an error, module is idempotent or check mode (in delete operation)
    type: str
    sample: "Nothing to change."
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_etag,
    get_registered_domains_api_instance,
)
from ..module_utils.v4.multidomain.helpers import get_registered_domain  # noqa: E402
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
    import ntnx_multidomain_py_client as multidomain_sdk  # noqa: E402
except ImportError:
    from ..module_utils.v4.sdk_mock import mock_sdk as multidomain_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    credentials_spec = dict(
        api_key=dict(type="str", required=True, no_log=True),
        key_id=dict(type="str", required=True),
    )

    registration_config_spec = dict(
        domain_ext_id=dict(type="str"),
        target_url=dict(type="str"),
        credentials=dict(
            type="dict",
            options=credentials_spec,
            obj=multidomain_sdk.RegistrationCredentials,
            no_log=False,
        ),
        tenant_ext_id=dict(type="str"),
    )

    tunnel_spec = dict(
        provider=dict(
            type="str",
            choices=["IKAT"],
            obj=multidomain_sdk.TunnelProvider,
        ),
        endpoint=dict(type="str"),
    )

    platform_data_spec = dict(
        connectivity_status=dict(type="str"),
        cluster_count=dict(type="int"),
        pc_version=dict(type="str"),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        dns_name=dict(type="str"),
        fqdn=dict(type="str"),
        location_ext_id=dict(type="str"),
        domain_ext_id=dict(type="str"),
        registration_state=dict(
            type="str",
            choices=[
                "UNREGISTERED",
                "REGISTERING",
                "REGISTERED",
                "UNREGISTERING",
                "REGISTRATION_ERROR",
                "UNREGISTRATION_ERROR",
                "DRAFT",
            ],
            obj=multidomain_sdk.RegistrationState,
        ),
        platform_data=dict(
            type="dict",
            options=platform_data_spec,
            obj=multidomain_sdk.PlatformData,
        ),
        api_credential_status=dict(
            type="str",
            choices=["VALID", "NEAR_EXPIRY", "EXPIRED"],
            obj=multidomain_sdk.ApiCredentialStatus,
        ),
        credential_issuer=dict(type="str"),
        type=dict(
            type="str",
            choices=["PC", "NKP"],
            obj=multidomain_sdk.RegisteredDomainType,
        ),
        tunnel=dict(
            type="dict",
            options=tunnel_spec,
            obj=multidomain_sdk.DomainTunnel,
        ),
        registration_config=dict(
            type="dict",
            options=registration_config_spec,
            obj=multidomain_sdk.RegistrationConfig,
        ),
    )
    return module_args


def create_registered_domain(module, registered_domains, result):
    validate_required_params(module, ["name", "type", "domain_ext_id"])

    sg = SpecGenerator(module)
    default_spec = multidomain_sdk.RegisteredDomain()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create registered domain spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = registered_domains.create_registered_domain(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating registered domain",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
        ext_id = get_entity_ext_id_from_task(
            task_status, rel=TASK_CONSTANTS.RelEntityType.REGISTERED_DOMAIN
        )
        if ext_id:
            resp = get_registered_domain(module, registered_domains, ext_id)
            result["ext_id"] = ext_id
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for Registered Domain"
                ),
                msg="Failed to get entity ext_id from task for Registered Domain",
            )

    result["changed"] = True


def check_registered_domain_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_registered_domain(module, registered_domains, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    current_spec = get_registered_domain(module, registered_domains, ext_id)

    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating registered domain", **result
        )

    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update registered domain spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_registered_domain_idempotency(
        current_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = registered_domains.update_registered_domain_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating registered domain",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_registered_domain(module, registered_domains, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())

    result["changed"] = True


def delete_registered_domain(module, registered_domains, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Registered domain with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    current_spec = get_registered_domain(module, registered_domains, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting registered domain", **result
        )

    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = registered_domains.delete_registered_domain_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting registered domain",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())

    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "present", ("name", "ext_id"), True),
            ("state", "absent", ("ext_id",)),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_multidomain_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "failed": False,
        "response": None,
    }

    registered_domains = get_registered_domains_api_instance(module)

    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_registered_domain(module, registered_domains, result)
        else:
            create_registered_domain(module, registered_domains, result)
    else:
        delete_registered_domain(module, registered_domains, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
