# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_action_template(module, api_instance, ext_id):
    """
    This method will return action template info using external ID.
    Args:
        module: Ansible module
        api_instance: ActionTemplatesApi instance from ntnx_devops_py_client sdk
        ext_id (str): action template info external ID
    return:
        action_template_info (object): action template info
    """
    try:
        return api_instance.get_action_template_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching action template info using ext_id",
        )
