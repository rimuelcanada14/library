from odoo import models, fields, api


class LibraryBook(models.Model):
    _inherit = 'library.book'

    author_id = fields.Many2one ('res.partner', required=True, string="Author")
    category_id = fields.Many2many ('library.book.category', string="Book Category")