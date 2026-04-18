from django.contrib import admin

from .models import Subject, Teacher


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
	list_display = ("name",)
	search_fields = ("name",)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
	list_display = (
		"first_name",
		"last_name",
		"email",
		"specialization_list",
	)
	search_fields = ("first_name", "last_name", "email")
	list_filter = ("specializations",)
	filter_horizontal = ("specializations",)

	def specialization_list(self, obj):
		return ", ".join(subject.name for subject in obj.specializations.all())
	specialization_list.short_description = "Specializations"
