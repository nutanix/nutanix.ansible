# Copyright: (c) 2024, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import traceback
from base64 import b64encode

from ansible.module_utils.basic import missing_required_lib

from ...constants import ALLOW_VERSION_NEGOTIATION
from ..api_logger import setup_api_logging
from ..utils import _apply_proxy_from_env

PRISM_SDK_IMP_ERROR = None
try:
    import ntnx_prism_py_client
except ImportError:
    PRISM_SDK_IMP_ERROR = traceback.format_exc()


def get_pc_api_client(module):
    """
    This method will return client to be used in api connection using
    given connection details.
    """
    if PRISM_SDK_IMP_ERROR:
        module.fail_json(
            missing_required_lib("ntnx_prism_py_client"), exception=PRISM_SDK_IMP_ERROR
        )

    config = ntnx_prism_py_client.Configuration()
    config.host = module.params.get("nutanix_host")
    config.port = module.params.get("nutanix_port")
    api_key = module.params.get("nutanix_api_key")
    nutanix_username = module.params.get("nutanix_username")
    nutanix_password = module.params.get("nutanix_password")
    if (not nutanix_username or not nutanix_password) and not (api_key):
        module.fail_json(
            msg="Either nutanix_username and nutanix_password or nutanix_api_key is required"
        )
    if api_key:
        config.set_api_key(api_key)
    else:
        config.username = nutanix_username
        config.password = nutanix_password
    config.verify_ssl = module.params.get("validate_certs")
    try:
        client = ntnx_prism_py_client.ApiClient(
            configuration=config, allow_version_negotiation=ALLOW_VERSION_NEGOTIATION
        )
    except TypeError:
        client = ntnx_prism_py_client.ApiClient(configuration=config)
    config.read_timeout = module.params.get("read_timeout")
    _apply_proxy_from_env(config, module)
    client = ntnx_prism_py_client.ApiClient(
        configuration=config, allow_version_negotiation=ALLOW_VERSION_NEGOTIATION
    )

    if not api_key:
        cred = "{0}:{1}".format(config.username, config.password)
        try:
            encoded_cred = b64encode(bytes(cred, encoding="ascii")).decode("ascii")
        except BaseException:
            encoded_cred = b64encode(bytes(cred).encode("ascii")).decode("ascii")
        auth_header = "Basic " + encoded_cred
        client.add_default_header(header_name="Authorization", header_value=auth_header)

    # Setup API logging if debug is enabled
    setup_api_logging(module, client)

    return client


def get_etag(data):
    """
    This method will fetch etag from a v4 api response.
    Args:
        data (dict): v4 api response
    """
    return ntnx_prism_py_client.ApiClient.get_etag(data)


def get_domain_manager_api_instance(module):
    """
    This method will return domain manager api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): domain manager api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.DomainManagerApi(api_client=api_client)


def get_domain_manager_backup_api_instance(module):
    """
    This method will return domain manager backup api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): domain manager backup api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.DomainManagerBackupsApi(api_client=api_client)


def get_tasks_api_instance(module):
    """
    This method will return tasks api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): tasks api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.TasksApi(api_client=api_client)


def get_categories_api_instance(module):
    """
    This method will return categories api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): categories api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.CategoriesApi(api_client=api_client)


def get_batches_api_instance(module):
    """
    This method will return batches api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): batches api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.BatchesApi(api_client=api_client)


def get_registration_api_instance(module):
    """
    This method will return Registration api instance.
    The v4 RegistrationApi exposes read-only endpoints under the Domain Manager
    (Prism Central) that describe clusters registered with it — Prism Elements
    (AOS), other Prism Centrals, and Witness VMs.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): Registration api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.RegistrationApi(api_client=api_client)


def get_domain_manager_protection_plan_api_instance(module):
    """
    This method will return domain manager protection plan api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): domain manager protection plan api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.DomainManagerProtectionPlanApi(api_client=api_client)


def get_infra_domain_api_instance(module):
    """
    This method will return infra domain api instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): infra domain api instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.InfraDomainApi(api_client=api_client)


def get_smtp_server_api_instance(module):
    """
    This method will return SMTP server API instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): SMTP server API instance
    """
    api_client = get_pc_api_client(module)
    return ntnx_prism_py_client.SmtpServerApi(api_client=api_client)
