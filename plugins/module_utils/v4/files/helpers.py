# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_quota_policy(
    module, api_instance, ext_id, file_server_ext_id, mount_target_ext_id
):
    """
    This method will return quota policy info using its external ID.
    Args:
        module: Ansible module
        api_instance: QuotaPoliciesApi instance from ntnx_files_py_client sdk
        ext_id (str): quota policy external ID
        file_server_ext_id (str): file server external ID
        mount_target_ext_id (str): mount target external ID
    return:
        info (object): quota policy info
    """
    try:
        return api_instance.get_quota_policy_by_id(
            fileServerExtId=file_server_ext_id,
            mountTargetExtId=mount_target_ext_id,
            extId=ext_id,
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching quota policy info using ext_id",
        )
