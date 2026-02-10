from odoo import models, fields, api
from odoo.exceptions import UserError


class ProjectTaskStructureReplicatorWizard(models.TransientModel):
    _name = "project.task.structure.replicator.wizard"
    _description = "Project Task Structure Replicator Wizard"

    name = fields.Char(default="Test Wizard")

    def action_test_ok(self):
        raise UserError("Todo OK")
