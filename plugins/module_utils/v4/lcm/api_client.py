# Copyright: (c) 2025, Nutanix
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
    import ntnx_lifecycle_py_client
except ImportError:
    SDK_IMP_ERROR = traceback.format_exc()


def get_api_client(module):
    """
    This method will return client to be used in api connection using
    given connection details.
    Args:
        module (object): Ansible module object
    return:
        client (object): api client object
    """
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_lifecycle_py_client"),
            exception=SDK_IMP_ERROR,
        )

    config = ntnx_lifecycle_py_client.Configuration()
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
        client = ntnx_lifecycle_py_client.ApiClient(
            configuration=config, allow_version_negotiation=ALLOW_VERSION_NEGOTIATION
        )
    except TypeError:
        client = ntnx_lifecycle_py_client.ApiClient(configuration=config)
    config.read_timeout = module.params.get("read_timeout")
    _apply_proxy_from_env(config, module)
    client = ntnx_lifecycle_py_client.ApiClient(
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
    return:
        etag (str): etag value
    """
    return ntnx_lifecycle_py_client.ApiClient.get_etag(data)


def get_prechecks_api_instance(module):
    """
    This method will return LCM prechecks API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM prechecks api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.PrechecksApi(api_client=api_client)


def get_config_api_instance(module):
    """
    This method will return LCM config API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM config api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.ConfigApi(api_client=api_client)


def get_upgrade_api_instance(module):
    """
    This method will return LCM upgrade API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM upgrade api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.UpgradesApi(api_client=api_client)


def get_inventory_api_instance(module):
    """
    This method will return LCM inventory API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM inventory api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.InventoryApi(api_client=api_client)


def get_status_api_instance(module):
    """
    This method will return LCM status API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM status api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.StatusApi(api_client=api_client)


def get_entity_api_instance(module):
    """
    This method will return LCM entity API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM entity api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.EntitiesApi(api_client=api_client)


def get_patched_images_api_instance(module):
    """
    This method will return LCM patched images API instance.

    The patched images APIs are part of the Life Cycle Management (LCM)
    namespace and are served by Foundation Central (FCVM), not Prism Central.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM patched images api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.PatchedImagesApi(api_client=api_client)


def get_claim_tokens_api_instance(module):
    """
    This method will return Foundation Central claim tokens API instance.

    Claim tokens are Foundation Central (FCVM) entities. When talking to a
    Foundation Central VM, point ``nutanix_host``/``nutanix_port`` at the FCVM
    endpoint rather than Prism Central.

    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 claim tokens api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.ClaimTokensApi(api_client=api_client)


def get_recommendations_api_instance(module):
    """
    This method will return LCM recommendations API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM recommendations api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.RecommendationsApi(api_client=api_client)


def get_lcm_histories_api_instance(module):
    """
    This method will return LCM histories API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM histories api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.LcmHistoriesApi(api_client=api_client)


def get_lcm_summaries_api_instance(module):
    """
    This method will return LCM summaries API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM summaries api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.LcmSummariesApi(api_client=api_client)


def get_foundation_central_config_api_instance(module):
    """
    This method will return Foundation Central config API instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 Foundation Central config api instance
    """
    # Foundation Central config exists at v4.3; disable negotiation so the SDK
    # is not downgraded to an older version that returns 404 for this endpoint.
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.FoundationCentralConfigApi(api_client=api_client)


def get_bundles_api_instance(module):
    """
    This method will return LCM bundles API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM bundles api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.BundlesApi(api_client=api_client)


def get_upgrade_selections_api_instance(module):
    """
    This method will return LCM Upgrade Selections API instance
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM upgrade selections api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.UpgradeSelectionsApi(api_client=api_client)


def get_notifications_api_instance(module):
    """
    This method will return LCM notifications API instance.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM notifications api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.NotificationsApi(api_client=api_client)


def get_nodes_api_instance(module):
    """
    This method will return Foundation Central Nodes API instance.

    The Nodes APIs under Life Cycle Management are served by Foundation
    Central (FCVM/Foundation), not by Prism Central. Wire the connection
    parameters to the Foundation Central endpoint before calling this.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 Nodes api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.NodesApi(api_client=api_client)


def get_installer_images_api_instance(module):
    """
    This method will return LCM installer images API instance.

    Note:
        The installer images APIs are served by Foundation Central (FCVM),
        NOT by Prism Central. The connection details (nutanix_host,
        nutanix_username, nutanix_password, nutanix_port) supplied to the
        module must therefore point to the FCVM/Foundation endpoint.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM installer images api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.InstallerImagesApi(api_client=api_client)


def get_hardware_providers_api_instance(module):
    """
    This method will return LCM hardware providers API instance.

    The hardware providers APIs are served by Foundation Central (FCVM),
    not Prism Central. The Foundation/FCVM endpoint must be supplied via
    the standard connection parameters (nutanix_host, nutanix_port, ...).
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM hardware providers api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.HardwareProvidersApi(api_client=api_client)


def get_lcm_images_api_instance(module):
    """
    This method will return LCM images API instance.

    The LCM images API lists downloaded LCM images on the cluster. This is
    served by Prism Central and is distinct from InstallerImagesApi (which
    is served by Foundation Central/FCVM).
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM ImagesApi instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.ImagesApi(api_client=api_client)


def get_foundation_central_logs_api_instance(module):
    """
    This method will return Foundation Central logs API instance.

    The Foundation Central logs APIs collect a Foundation Central log bundle
    for a given time window.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 Foundation Central logs api instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.FoundationCentralLogsApi(api_client=api_client)


def get_install_api_instance(module):
    """
    This method will return LCM installs API instance.

    The installs API performs an install operation on one or more LCM entities
    on the target cluster identified by the X-Cluster-Id header. It is served
    by Prism Central.
    Args:
        module (object): Ansible module object
    return:
        api_instance (object): v4 LCM InstallsApi instance
    """
    api_client = get_api_client(module)
    return ntnx_lifecycle_py_client.InstallsApi(api_client=api_client)
