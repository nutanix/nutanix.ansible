# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_replication_policy(module, api_instance, ext_id):
    """
    This method will return replication policy info using external ID.
    Args:
        module: Ansible module
        api_instance: ReplicationPoliciesApi instance from ntnx_files_py_client sdk
        ext_id (str): replication policy external ID
    return:
        replication_policy_info (object): replication policy info
    """
    try:
        return api_instance.get_replication_policy_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching replication policy info using ext_id",
        )


def get_vdi_user_session(
    module, api_instance, file_server_ext_id, replication_policy_ext_id, ext_id
):
    """
    This method will return VDI user session info using external IDs.
    Args:
        module: Ansible module
        api_instance: ReplicationPoliciesApi instance from ntnx_files_py_client sdk
        file_server_ext_id (str): file server external ID
        replication_policy_ext_id (str): VDI sync replication policy external ID
        ext_id (str): VDI user session external ID
    return:
        vdi_user_session_info (object): VDI user session info
    """
    try:
        return api_instance.get_vdi_user_session_by_id(
            fileServerExtId=file_server_ext_id,
            replicationPolicyExtId=replication_policy_ext_id,
            extId=ext_id,
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching VDI user session info using ext_id",
        )
