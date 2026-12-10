from django.db import transaction

from apps.administration.models.user import User
from apps.administration.models.register_request import RegisterRequest

@transaction.atomic
def review_request(request_id, approve):
    req = RegisterRequest.objects.select_for_update().get(pk= request_id)
    if req.status!=RegisterRequest.Status.PENDING:
        return False
    
    if approve:
        if User.objects.filter(username=req.username).exists():
            return False
        User.objects.create(username=req.username, password=req.password_hash)
        req.status = RegisterRequest.Status.APPROVED
    else:
        req.status = RegisterRequest.Status.REJECTED
        
    req.save(update_fields=["status"])
    return True