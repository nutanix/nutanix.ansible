# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_replication_job(module, api_instance, ext_id):
    """
    This method will return replication job info using its ext_id.
    Args:
        module: Ansible module
        api_instance: ReplicationJobsApi instance from ntnx_files_py_client sdk
        ext_id (str): replication job external ID
    return:
        info (object): replication job info
    """
    try:
        return api_instance.get_replication_job_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching replication job info using ext_id",
        )
