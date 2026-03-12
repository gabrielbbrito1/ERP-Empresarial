from rest_framework.views import APIView
from rest_framework.exceptions import APIException

from accounts.models import User_Groups, Group_Permission
from companies.models import Enterprise, Employee
from typing import Any


class Base(APIView):
    def get_enterprise_user(self, user_id) -> dict[str, Any] | None:
        enterprise = {
            "is_owner": False,
            "permissions": [],
        }

        enterprise["is_owner"] = Enterprise.objects.filter(user_id=user_id).exists()

        if enterprise["is_owner"]:
            return enterprise

        employee = Employee.objects.filter(user_id=user_id).first()

        if not employee:
            raise APIException("Usuário não é funcionário da empresa")

        user_groups = User_Groups.objects.filter(user_id=user_id).all()

        for g in user_groups:
            group = g.group
            group_permissions = Group_Permission.objects.filter(group_id=group.id).all()

            for p in group_permissions:
                enterprise["permissions"].append({
                    "id": p.permission.id,
                    "label": p.permission.label,
                    "codename": p.permission.codename,
                })
        return enterprise
