from django.shortcuts import redirect, render

from .models import Profile


def profile_view(request):
    profile = Profile.objects.filter(pk=1).first()
    errors = {}
    success_message = request.GET.get("success", "")

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        age_value = request.POST.get("age", "").strip()

        if not name:
            errors["name"] = "Name should not be empty."

        try:
            age = int(age_value)
            if age <= 0:
                errors["age"] = "Age should be a positive number."
        except (TypeError, ValueError):
            errors["age"] = "Age should be a positive number."
            age = None

        if not errors:
            if profile is None:
                Profile.objects.create(name=name, age=age)
                return redirect("/profile/?success=Profile created successfully.")

            profile.name = name
            profile.age = age
            profile.save()
            return redirect("/profile/?success=Profile updated successfully.")

        form_data = {"name": name, "age": age_value}
    else:
        form_data = {
            "name": profile.name if profile else "",
            "age": profile.age if profile else "",
        }

    return render(
        request,
        "profile/profile.html",
        {
            "profile": profile,
            "form_data": form_data,
            "errors": errors,
            "success_message": success_message,
        },
    )
