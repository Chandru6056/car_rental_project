def user_role(request):
    if request.user.is_authenticated:
        return{
            'is_owner':request.user.groups.filter(name="CarOwner").exists()
        }
    return {"is_owner": False}