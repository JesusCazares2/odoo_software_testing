from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
from odoo import fields

class TestLunchOrder(TransactionCase):

    def setUp(self):
        super().setUp()

        # Create a product category
        self.category = self.env['lunch.product.category'].create({
            'name': 'Sandwiches'
        })

        # Create a partner and lunch supplier
        partner = self.env['res.partner'].create({'name': 'Supplier'})
        self.supplier = self.env['lunch.supplier'].create({
            'partner_id': partner.id,
            'topping_quantity_1': '1',
        })

        # Create a product
        self.product = self.env['lunch.product'].create({
            'name': 'Sandwich',
            'price': 10.00,
            'category_id': self.category.id,
            'supplier_id': self.supplier.id,
        })

        # Create a topping
        self.topping1 = self.env['lunch.topping'].create({
            'name': 'Cheese',
            'price': 1.0,
            'supplier_id': self.supplier.id,
            'topping_category': 1, 
        })

        self.LunchOrder = self.env['lunch.order']

    # Positive test: Create Lunch Order
    def test_create_lunch_order_success(self):
        order = self.LunchOrder.create({
            'product_id': self.product.id,
            'date': fields.Date.today(),
            'quantity': 1,
            'topping_ids_1': [(6, 0, [self.topping1.id])],
        })

        self.assertEqual(order.product_id, self.product)
        self.assertEqual(order.quantity, 1)
        self.assertIn(self.topping1, order.topping_ids_1)

    # Negative Test: Missing product
    def test_create_lunch_order_no_product(self):
        with self.assertRaises(Exception):
            self.LunchOrder.create({
                'date': fields.Date.today(),
                'quantity': 1,
            })

    # Negative Test: Invalid toppings
    def test_create_lunch_order_invalid_toppings(self):
        order = self.LunchOrder.new({
            'product_id': self.product.id,
            'date': fields.Date.today(),
            'quantity': 1,
        })
        with self.assertRaises(ValidationError):
            order._check_topping_quantity()

