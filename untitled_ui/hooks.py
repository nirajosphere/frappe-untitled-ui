app_name = "untitled_ui"
app_title = "Untitled UI"
app_publisher = "Niraj Gohel"
app_description = "Untitled UI for Frappe"
app_email = "niraj@aavatto.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "untitled_ui",
# 		"logo": "/assets/untitled_ui/logo.png",
# 		"title": "Untitled UI",
# 		"route": "/untitled_ui",
# 		"has_permission": "untitled_ui.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_css = [
    "https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4",
    "/assets/untitled_ui/css/colors.css",
    "/assets/untitled_ui/css/typography.css",
    "/assets/untitled_ui/css/shadows.css",
    "/assets/untitled_ui/css/spacing.css",
    "/assets/untitled_ui/css/input.css",
    "/assets/untitled_ui/css/button.css",
    "/assets/untitled_ui/css/checkbox.css",
    "/assets/untitled_ui/css/dropdown.css",
    "/assets/untitled_ui/css/breadcrumbs.css",
    "/assets/untitled_ui/css/sidebar.css",
    "/assets/untitled_ui/css/untitled_ui.css"]
app_include_js = "/assets/untitled_ui/js/untitled_ui.js"

# include js, css files in header of web template
# web_include_css = "/assets/untitled_ui/css/untitled_ui.css"
# web_include_js = "/assets/untitled_ui/js/untitled_ui.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "untitled_ui/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "untitled_ui/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "untitled_ui.utils.jinja_methods",
# 	"filters": "untitled_ui.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "untitled_ui.install.before_install"
# after_install = "untitled_ui.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "untitled_ui.uninstall.before_uninstall"
# after_uninstall = "untitled_ui.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "untitled_ui.utils.before_app_install"
# after_app_install = "untitled_ui.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "untitled_ui.utils.before_app_uninstall"
# after_app_uninstall = "untitled_ui.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "untitled_ui.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"untitled_ui.tasks.all"
# 	],
# 	"daily": [
# 		"untitled_ui.tasks.daily"
# 	],
# 	"hourly": [
# 		"untitled_ui.tasks.hourly"
# 	],
# 	"weekly": [
# 		"untitled_ui.tasks.weekly"
# 	],
# 	"monthly": [
# 		"untitled_ui.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "untitled_ui.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "untitled_ui.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "untitled_ui.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "untitled_ui.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["untitled_ui.utils.before_request"]
# after_request = ["untitled_ui.utils.after_request"]

# Job Events
# ----------
# before_job = ["untitled_ui.utils.before_job"]
# after_job = ["untitled_ui.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"untitled_ui.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

