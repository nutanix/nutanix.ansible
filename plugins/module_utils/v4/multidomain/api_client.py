# Copyright: (c) 2026, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

import traceback
from base64 import b64encode

from ansible.module_utils.basic import missing_required_lib

from ...constants import ALLOW_VERSION_NEGOTIATION
from ..api_logger import setup_api_logging
from ..utils import _apply_proxy_from_env

SDK_IMP_ERROR = None
try:
    import ntnx_multidomain_py_client
except ImportError:
    SDK_IMP_ERROR = traceback.format_exc()


def get_api_client(module):
    """
    Return an API client configured with the module's connection details.
    Args:
        module (object): Ansible module object
    Returns:
        client (object): ApiClient instance
    """
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_multidomain_py_client"),
            exception=SDK_IMP_ERROR,
        )

    config = ntnx_multidomain_py_client.Configuration()
    config.host = module.params.get("nutanix_host")
    config.port = module.params.get("nutanix_port")
    api_key = module.params.get("nutanix_api_key")
    nutanix_username = module.params.get("nutanix_username")
    nutanix_password = module.params.get("nutanix_password")
    if (not nutanix_username or not nutanix_password) and not api_key:
        module.fail_json(
            msg="Either nutanix_username and nutanix_password"
            " or nutanix_api_key is required"
        )
    if api_key:
        config.set_api_key(api_key)
    else:
        config.username = nutanix_username
        config.password = nutanix_password
    config.verify_ssl = module.params.get("validate_certs")
    config.read_timeout = module.params.get("read_timeout")
    _apply_proxy_from_env(config, module)
    try:
        client = ntnx_multidomain_py_client.ApiClient(
            configuration=config,
            allow_version_negotiation=ALLOW_VERSION_NEGOTIATION,
        )
    except TypeError:
        client = ntnx_multidomain_py_client.ApiClient(configuration=config)
    if not api_key:
        cred = "{0}:{1}".format(config.username, config.password)
        try:
            encoded_cred = b64encode(bytes(cred, encoding="ascii")).decode("ascii")
        except BaseException:
            encoded_cred = b64encode(bytes(cred).encode("ascii")).decode("ascii")
        auth_header = "Basic " + encoded_cred
        client.add_default_header(header_name="Authorization", header_value=auth_header)

    setup_api_logging(module, client)
    return client


def get_etag(data):
    """
    This method will fetch etag from a v4 api response.
    Args:
        data (object): v4 api response data object
    Returns:
        etag (str): etag value
    """
    return ntnx_multidomain_py_client.ApiClient.get_etag(data)


def get_projects_api_instance(module):
    """
    This method will return projects api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): ProjectsApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.ProjectsApi(api_client=api_client)


def get_resource_groups_api_instance(module):
    """
    This method will return resource groups api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): ResourceGroupsApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.ResourceGroupsApi(api_client=api_client)


def get_content_repositories_api_instance(module):
    """
    This method will return content repositories api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): ContentRepositoriesApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.ContentRepositoriesApi(api_client=api_client)


def get_external_repositories_api_instance(module):
    """
    This method will return external repositories api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): ExternalRepositoriesApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.ExternalRepositoriesApi(api_client=api_client)


def get_registered_domains_api_instance(module):
    """
    This method will return registered domains api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): RegisteredDomainsApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.RegisteredDomainsApi(api_client=api_client)


def get_local_domain_api_instance(module):
    """
    This method will return local domain api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): LocalDomainApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.LocalDomainApi(api_client=api_client)


def get_object_storage_configs_api_instance(module):
    """
    This method will return object storage configs api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): ObjectStorageConfigsApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.ObjectStorageConfigsApi(api_client=api_client)


def get_locations_api_instance(module):
    """
    This method will return locations api instance.
    Args:
        module (object): Ansible module object
    Returns:
        api_instance (object): LocationsApi instance
    """
    api_client = get_api_client(module)
    return ntnx_multidomain_py_client.LocationsApi(api_client=api_client)
