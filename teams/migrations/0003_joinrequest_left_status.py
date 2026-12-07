from django.db import migrations, models


def mark_stale_accepted_as_left(apps, schema_editor):
    """Accepted requests whose member is no longer on the team were voluntary leaves."""
    JoinRequest = apps.get_model("teams", "JoinRequest")
    Membership = apps.get_model("teams", "Membership")
    for join_request in JoinRequest.objects.filter(status="accepted"):
        if not Membership.objects.filter(project_id=join_request.project_id, user_id=join_request.applicant_id).exists():
            join_request.status = "left"
            join_request.save(update_fields=["status"])


def unmark_left(apps, schema_editor):
    """Reverse: turn "left" back into "accepted"."""
    JoinRequest = apps.get_model("teams", "JoinRequest")
    JoinRequest.objects.filter(status="left").update(status="accepted")


class Migration(migrations.Migration):

    dependencies = [
        ("teams", "0002_member_removal"),
    ]

    operations = [
        migrations.AlterField(
            model_name="joinrequest",
            name="status",
            field=models.CharField(
                choices=[
                    ("pending", "Pending"),
                    ("accepted", "Accepted"),
                    ("rejected", "Rejected"),
                    ("withdrawn", "Withdrawn"),
                    ("cancelled", "Cancelled"),
                    ("removed", "Removed"),
                    ("left", "Left team"),
                ],
                default="pending",
                max_length=12,
            ),
        ),
        migrations.RunPython(mark_stale_accepted_as_left, unmark_left),
    ]