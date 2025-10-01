from odoo import models, fields, api


class LibraryBookCategory(models.Model):
    _name = 'library.book.category'

    name = fields.Char(required=True, string="Name")

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Category name must be unique.')
    ]