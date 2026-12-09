#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
module: ntnx_object_stores_data_movement_targets_v2
short_description: Create, Update, Delete a data movement target for a Nutanix Object store
version_added: "2.7.0"
description:
    - Create a new data movement target resource under the given Object store.
    - Update an existing data movement target under the given Object store.
    - Delete a data movement target under the given Object store.
    - This module uses PC v4 APIs based SDKs.
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user
      performing the operation.
    - >-
      B(Create Endpoint Object Store) -
      Required Roles: Objects Admin, Objects Editor, Prism Admin, Super Admin
    - >-
      B(Update Endpoint Object Store) -
      Required Roles: Objects Admin, Objects Editor, Prism Admin, Super Admin
    - >-
      B(Delete Endpoint Object Store) -
      Required Roles: Objects Admin, Objects Editor, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=objects)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present) and C(ext_id) is not provided, the module
              will create the data movement target.
            - If C(state) is C(present) and C(ext_id) is provided, the module will
              update the data movement target.
            - If C(state) is C(absent) and C(ext_id) is provided, the module will
              delete the data movement target.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The External ID of the data movement target in the Object store.
            - Required for update and delete operations.
        type: str
        required: false
    object_store_ext_id:
        description:
            - The External ID of the Object Store.
        type: str
        required: true
    name:
        description:
            - The name of the data movement target in the Object store.
            - The name can contain only letters, numbers, and hyphens but must begin
              with a letter and end with a letter or a number.
            - For example - C(data-movement-target-1).
            - Required for create operation.
        type: str
        required: false
    details:
        description:
            - The details specific to the type of the data movement target in the
              Object store.
            - Exactly one of C(ntnx_objects) or C(s3) must be supplied.
            - Required for create operation.
        type: dict
        required: false
        suboptions:
            ntnx_objects:
                description:
                    - Nutanix Objects Data Movement Target Definition.
                    - Remote Nutanix Objects data movement target details.
                type: dict
                required: false
                suboptions:
                    object_store_ext_id:
                        description:
                            - The External ID of the remote Object store associated with
                              the Nutanix Objects data movement target.
                        type: str
                        required: true
                    object_store_fqdn:
                        description:
                            - The fully qualified domain name (FQDN) of the Nutanix
                              Objects associated with the data movement target.
                            - The FQDNs must consist of at least 2 parts separated by a
                              C(.).
                            - Each part can contain upper and lower case letters, digits,
                              hyphens or underscores but must begin and end with a letter.
                            - Each part can be up to 63 characters long.
                            - For example - C(objects-0.pc_nutanix.com).
                        type: dict
                        required: true
                        suboptions:
                            value:
                                description:
                                    - The fully qualified domain name of the host.
                                type: str
                                required: true
                    domain_manager_ext_id:
                        description:
                            - The External ID of the Domain Manager (Prism Central)
                              instance that hosts the remote Nutanix Objects.
                            - This instance should already be registered with Prism
                              Central that is hosting the source Object store if the
                              source and target Object stores are hosted in different
                              Prism Central instances.
                        type: str
                        required: true
                    object_store_public_network_ips:
                        description:
                            - The public network IP addresses of the Nutanix Objects
                              associated with the data movement target.
                        type: list
                        elements: dict
                        required: true
                        suboptions:
                            ipv4:
                                description:
                                    - An unique address that identifies a device on the
                                      internet or a local network in IPv4 format.
                                type: dict
                                required: false
                                suboptions:
                                    value:
                                        description:
                                            - The IPv4 address of the host.
                                        type: str
                                        required: true
                                    prefix_length:
                                        description:
                                            - The prefix length of the network to which
                                              this host IPv4 address belongs.
                                        type: int
                                        required: false
                            ipv6:
                                description:
                                    - An unique address that identifies a device on the
                                      internet or a local network in IPv6 format.
                                type: dict
                                required: false
                                suboptions:
                                    value:
                                        description:
                                            - The IPv6 address of the host.
                                        type: str
                                        required: true
                                    prefix_length:
                                        description:
                                            - The prefix length of the network to which
                                              this host IPv6 address belongs.
                                        type: int
                                        required: false
            s3:
                description:
                    - S3 Data Movement Target Definition.
                    - S3-compatible data movement target details.
                type: dict
                required: false
                suboptions:
                    connection_config:
                        description:
                            - Connection settings for HTTPS or custom S3 endpoint
                              (host, port, TLS).
                        type: dict
                        required: true
                        suboptions:
                            ip_address_or_hostname:
                                description:
                                    - Hostname or IP address of the endpoint.
                                    - An unique address that identifies a device on the
                                      internet or a local network in IPv4/IPv6 format or a
                                      Fully Qualified Domain Name.
                                type: dict
                                required: true
                                suboptions:
                                    ipv4:
                                        description:
                                            - An unique address that identifies a device on
                                              the internet or a local network in IPv4
                                              format.
                                        type: dict
                                        required: false
                                        suboptions:
                                            value:
                                                description:
                                                    - The IPv4 address of the host.
                                                type: str
                                                required: true
                                            prefix_length:
                                                description:
                                                    - The prefix length of the network to
                                                      which this host IPv4 address belongs.
                                                type: int
                                                required: false
                                    ipv6:
                                        description:
                                            - An unique address that identifies a device on
                                              the internet or a local network in IPv6
                                              format.
                                        type: dict
                                        required: false
                                        suboptions:
                                            value:
                                                description:
                                                    - The IPv6 address of the host.
                                                type: str
                                                required: true
                                            prefix_length:
                                                description:
                                                    - The prefix length of the network to
                                                      which this host IPv6 address belongs.
                                                type: int
                                                required: false
                                    fqdn:
                                        description:
                                            - A fully qualified domain name that specifies
                                              its exact location in the tree hierarchy of
                                              the Domain Name System.
                                        type: dict
                                        required: false
                                        suboptions:
                                            value:
                                                description:
                                                    - The fully qualified domain name of
                                                      the host.
                                                type: str
                                                required: true
                            port:
                                description:
                                    - TCP port (default 443).
                                type: int
                                required: false
                            should_skip_certificate_validation:
                                description:
                                    - When true, skip TLS certificate validation.
                                type: bool
                                required: false
                            certificate:
                                description:
                                    - PEM-encoded certificate for custom TLS.
                                type: str
                                required: false
                            basic_auth:
                                description:
                                    - An authentication scheme that requires the client to
                                      present a username and password.
                                    - The server will service the request only if it can
                                      validate the user-ID and password for the protection
                                      space of the Request-URI.
                                type: dict
                                required: false
                                suboptions:
                                    username:
                                        description:
                                            - Username required for the basic auth scheme.
                                            - As per RFC 2617 usernames might be case
                                              sensitive.
                                        type: str
                                        required: true
                                    password:
                                        description:
                                            - Password required for the basic auth scheme.
                                        type: str
                                        required: true
                    credentials:
                        description:
                            - S3 authentication configuration.
                            - Contains a mandatory C(auth_config) field that is one of
                              AccessKeyCredentials or S3ManagedIdentityAuth.
                        type: dict
                        required: true
                        suboptions:
                            auth_config:
                                description:
                                    - Authentication configuration for S3.
                                    - Must be one of C(access_key_credentials) (access key
                                      ID and secret) or C(s3_managed_identity_auth)
                                      (cloud-managed identity).
                                type: dict
                                required: true
                                suboptions:
                                    access_key_credentials:
                                        description:
                                            - Access key ID and secret for object store
                                              authentication.
                                        type: dict
                                        required: false
                                        suboptions:
                                            access_key_id:
                                                description:
                                                    - Access key ID.
                                                type: str
                                                required: true
                                            secret_access_key:
                                                description:
                                                    - Secret access key.
                                                type: str
                                                required: true
                                    s3_managed_identity_auth:
                                        description:
                                            - Use cloud-managed identity (e.g., AWS IAM
                                              roles) for S3 authentication.
                                            - No additional credentials required when the
                                              application runs in a supported cloud
                                              environment.
                                            - This branch has no fields; supply it as an
                                              empty mapping.
                                        type: dict
                                        required: false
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
- name: Create a Nutanix Objects data movement target
  nutanix.ncp.ntnx_object_stores_data_movement_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    name: "data-movement-target-1"
    details:
      ntnx_objects:
        object_store_ext_id: "00062664-c65f-f854-65af-7cc25581f458"
        object_store_fqdn:
          value: "objects-0.pc.nutanix.com"
        domain_manager_ext_id: "00062664-c65f-f854-65af-7cc25581f459"
        object_store_public_network_ips:
          - ipv4:
              value: "10.10.10.10"
          - ipv4:
              value: "10.10.10.11"
  register: result

- name: Create an S3 data movement target
  nutanix.ncp.ntnx_object_stores_data_movement_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    name: "s3-data-movement-target-1"
    details:
      s3:
        connection_config:
          ip_address_or_hostname:
            fqdn:
              value: "s3-compatible-endpoint.com"
          should_skip_certificate_validation: false
        credentials:
          auth_config:
            access_key_credentials:
              access_key_id: "access-key-id-1"
              secret_access_key: "secret-access-key-1"
  register: result

- name: Update a data movement target for an object store
  nutanix.ncp.ntnx_object_stores_data_movement_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    ext_id: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"
    name: "data-movement-target-1-updated"
    details:
      ntnx_objects:
        object_store_ext_id: "00062664-c65f-f854-65af-7cc25581f458"
        object_store_fqdn:
          value: "objects-1.pc.nutanix.com"
        domain_manager_ext_id: "00062664-c65f-f854-65af-7cc25581f459"
        object_store_public_network_ips:
          - ipv4:
              value: "10.10.10.20"
  register: result

- name: Delete a data movement target for an object store
  nutanix.ncp.ntnx_object_stores_data_movement_targets_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    ext_id: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting a data movement target.
        - For Create, the API returns the data movement target entity directly.
        - For Update, if C(wait) is true it will contain the data movement target
          details; if C(wait) is false it will contain the task details.
        - For Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "tenant_id": "4cf559d1-4510-4f5f-ab44-008b4600f2b1",
            "ext_id": "8e36bec3-b4a4-427a-b54f-600604fd1e4c",
            "links": [
                {
                    "href": "string",
                    "rel": "string"
                }
            ],
            "name": "data-movement-target-1",
            "type": "NTNX_OBJECTS",
            "details": {
                "object_store_ext_id": "00062664-c65f-f854-65af-7cc25581f458",
                "object_store_fqdn": {
                    "value": "objects-0.pc.nutanix.com"
                },
                "domain_manager_name": "alpha",
                "domain_manager_ext_id": "00062664-c65f-f854-65af-7cc25581f459",
                "object_store_public_network_ips": [
                    {
                        "ipv4": {
                            "value": "92.41.252.152",
                            "prefix_length": 32
                        },
                        "ipv6": {
                            "value": "0047:3611:a7d9:a64d:f8dd:fd83:9c6c:4eae",
                            "prefix_length": 128
                        }
                    }
                ]
            }
        }

task_ext_id:
    description: The external ID of the task.
    returned: when the operation is update or delete
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
    description: The external ID of the data movement target.
    returned: always
    type: str
    sample: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"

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
    returned: When there is an error, module is idempotent or in check mode operation
    type: str
    sample: "Api Exception raised while creating object store data movement target"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.objects.api_client import (  # noqa: E402
    get_data_movement_targets_api_instance,
    get_etag,
)
from ..module_utils.v4.objects.helpers import get_data_movement_target  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_objects_py_client as objects_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as objects_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    fqdn_spec = dict(
        value=dict(type="str", required=True),
    )
    ipv4_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )
    ipv6_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )
    ip_address_spec = dict(
        ipv4=dict(
            type="dict",
            options=ipv4_spec,
            obj=objects_sdk.IPv4Address,
        ),
        ipv6=dict(
            type="dict",
            options=ipv6_spec,
            obj=objects_sdk.IPv6Address,
        ),
    )
    ip_address_or_hostname_spec = dict(
        ipv4=dict(
            type="dict",
            options=ipv4_spec,
            obj=objects_sdk.IPv4Address,
        ),
        ipv6=dict(
            type="dict",
            options=ipv6_spec,
            obj=objects_sdk.IPv6Address,
        ),
        fqdn=dict(
            type="dict",
            options=fqdn_spec,
            obj=objects_sdk.FQDN,
        ),
    )
    basic_auth_spec = dict(
        username=dict(type="str", required=True),
        password=dict(type="str", required=True, no_log=True),
    )
    connection_config_spec = dict(
        ip_address_or_hostname=dict(
            type="dict",
            required=True,
            options=ip_address_or_hostname_spec,
            obj=objects_sdk.IPAddressOrFQDN,
        ),
        port=dict(type="int"),
        should_skip_certificate_validation=dict(type="bool"),
        certificate=dict(type="str"),
        basic_auth=dict(
            type="dict",
            options=basic_auth_spec,
            obj=objects_sdk.BasicAuth,
        ),
    )
    access_key_credentials_spec = dict(
        access_key_id=dict(type="str", required=True),
        secret_access_key=dict(type="str", required=True, no_log=True),
    )
    auth_config_spec = dict(
        access_key_credentials=dict(
            type="dict",
            options=access_key_credentials_spec,
            no_log=True,
        ),
        s3_managed_identity_auth=dict(
            type="dict",
            options=dict(),
        ),
    )
    credentials_spec = dict(
        auth_config=dict(
            type="dict",
            required=True,
            options=auth_config_spec,
            obj={
                "access_key_credentials": objects_sdk.AccessKeyCredentials,
                "s3_managed_identity_auth": objects_sdk.S3ManagedIdentityAuth,
            },
            mutually_exclusive=[
                ("access_key_credentials", "s3_managed_identity_auth"),
            ],
            required_one_of=[
                ("access_key_credentials", "s3_managed_identity_auth"),
            ],
        ),
    )
    ntnx_objects_spec = dict(
        object_store_ext_id=dict(type="str", required=True),
        object_store_fqdn=dict(
            type="dict",
            required=True,
            options=fqdn_spec,
            obj=objects_sdk.FQDN,
        ),
        domain_manager_ext_id=dict(type="str", required=True),
        object_store_public_network_ips=dict(
            type="list",
            elements="dict",
            required=True,
            options=ip_address_spec,
            obj=objects_sdk.IPAddress,
        ),
    )
    s3_spec = dict(
        connection_config=dict(
            type="dict",
            required=True,
            options=connection_config_spec,
            obj=objects_sdk.ConnectionConfig,
        ),
        credentials=dict(
            type="dict",
            required=True,
            options=credentials_spec,
            obj=objects_sdk.S3Credentials,
        ),
    )
    details_spec = dict(
        ntnx_objects=dict(
            type="dict",
            options=ntnx_objects_spec,
        ),
        s3=dict(
            type="dict",
            options=s3_spec,
        ),
    )
    module_args = dict(
        state=dict(type="str", default="present", choices=["present", "absent"]),
        ext_id=dict(type="str"),
        object_store_ext_id=dict(type="str", required=True),
        name=dict(type="str"),
        details=dict(
            type="dict",
            options=details_spec,
            obj={
                "ntnx_objects": objects_sdk.NTNXObjectsDataMovementTarget,
                "s3": objects_sdk.S3DataMovementTarget,
            },
            mutually_exclusive=[("ntnx_objects", "s3")],
            required_one_of=[("ntnx_objects", "s3")],
        ),
    )
    return module_args


def create_data_movement_target(module, data_movement_targets_api, result):
    validate_required_params(module, ["object_store_ext_id", "name", "details"])
    object_store_ext_id = module.params.get("object_store_ext_id")

    sg = SpecGenerator(module)
    default_spec = objects_sdk.DataMovementTarget()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object store data movement target spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        result["msg"] = (
            "Data movement target would be created for object store with "
            "ext_id: {0} (check mode).".format(object_store_ext_id)
        )
        return

    try:
        resp = data_movement_targets_api.create_data_movement_target(
            objectStoreExtId=object_store_ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating object store data movement target",
        )

    result["ext_id"] = resp.data.ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    result["changed"] = True


def check_data_movement_target_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_data_movement_target(module, data_movement_targets_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    old_spec = get_data_movement_target(
        module, data_movement_targets_api, object_store_ext_id, ext_id
    )

    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object store data movement target update spec",
            **result,
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        result["msg"] = (
            "Data movement target with ext_id: {0} would be updated "
            "(check mode).".format(ext_id)
        )
        return

    if check_data_movement_target_idempotency(
        old_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating object store data movement target",
            **result,
        )
    kwargs = {"if_match": etag}

    try:
        resp = data_movement_targets_api.update_data_movement_target_by_id(
            objectStoreExtId=object_store_ext_id,
            extId=ext_id,
            body=update_spec,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating object store data movement target",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_data_movement_target(
            module, data_movement_targets_api, object_store_ext_id, ext_id
        )
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_data_movement_target(module, data_movement_targets_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Data movement target with ext_id: {0} will be deleted.".format(
            ext_id
        )
        return

    old_spec = get_data_movement_target(
        module, data_movement_targets_api, object_store_ext_id, ext_id
    )
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting object store data movement target",
            **result,
        )
    kwargs = {"if_match": etag}

    try:
        resp = data_movement_targets_api.delete_data_movement_target_by_id(
            objectStoreExtId=object_store_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting object store data movement target",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id, True)
        result["response"] = strip_internal_attributes(resp.to_dict())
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
            msg=missing_required_lib("ntnx_objects_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "failed": False,
        "response": None,
    }
    data_movement_targets_api = get_data_movement_targets_api_instance(module)
    state = module.params.get("state")
    if state == "absent":
        delete_data_movement_target(module, data_movement_targets_api, result)
    elif module.params.get("ext_id"):
        update_data_movement_target(module, data_movement_targets_api, result)
    else:
        create_data_movement_target(module, data_movement_targets_api, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
