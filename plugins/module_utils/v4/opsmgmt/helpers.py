# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception


def get_dashboard(module, api_instance, ext_id):
    """
    This method will return dashboard info using its external ID.
    Args:
        module: Ansible module
        api_instance: DashboardApi instance from ntnx_opsmgmt_py_client sdk
        ext_id (str): dashboard external ID
    return:
        info (object): dashboard info
    """
    try:
        return api_instance.get_dashboard_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching dashboard info using ext_id",
        )


def get_dashboard_settings(module, api_instance):
    """
    This method will return the global dashboard settings.
    Args:
        module: Ansible module
        api_instance: DashboardSettingsApi instance from ntnx_opsmgmt_py_client sdk
    return:
        info (object): dashboard settings info
    """
    try:
        return api_instance.get_dashboard_settings().data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching dashboard settings info",
        )
