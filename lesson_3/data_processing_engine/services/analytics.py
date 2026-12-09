class SalesAnalytics:
    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0
        self.units_by_product = {}
        self.revenue_by_product = {}
        self.revenue_by_category = {}

    def add_sale(self, sale):
        self.total_sales += 1
        if sale.status != "completed":
            return
        revenue = sale.quantity * sale.price
        self.completed_sales += 1
        self.total_revenue += revenue
        self.units_by_product[sale.product] = \
            self.units_by_product.get(sale.product, 0) + sale.quantity
        self.revenue_by_product[sale.product] = \
            self.revenue_by_product.get(sale.product, 0.0) + revenue
        self.revenue_by_category[sale.category] = \
            self.revenue_by_category.get(sale.category, 0.0) + revenue

    @property
    def average_check(self):
        if self.completed_sales == 0:
            return 0.0
        return self.total_revenue / self.completed_sales

    @property
    def most_popular_product(self):
        if not self.units_by_product:
            return "-"
        return min(self.units_by_product.items(), key=lambda x: (-x[1], x[0]))[0]

    @property
    def top_category(self):
        if not self.revenue_by_category:
            return "-"
        return min(self.revenue_by_category.items(), key=lambda x: (-x[1], x[0]))[0]

    def top_products(self, n=5):
        items = sorted(self.revenue_by_product.items(), key=lambda x: (-x[1], x[0]))
        return items[:n]

    def build_report(self):
        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {self.average_check:.2f}",
            "",
            f"Most popular product: {self.most_popular_product}",
            f"Highest revenue category: {self.top_category}",
            "",
            "Top 5 products:",
        ]
        for i, (name, revenue) in enumerate(self.top_products(), 1):
            lines.append(f"{i}. {name} - {revenue:.2f}")
        lines.append("=====================================")
        return "\n".join(lines) + "\n"