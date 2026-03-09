from django.shortcuts import render,redirect
from stock_app.models import StockDb,SaleDb

# Create your views here.

def add_stock(request):
    return render(request, "add_stock.html")

def save_stock(request):
    if request.method == "POST":
        pdct = request.POST.get("product")
        qty = request.POST.get("quantity")
        cp = request.POST.get("cost_price")
        rp = request.POST.get("ret_price")
        p_date = request.POST.get("pur_date")
        e_date = request.POST.get("exp_date")

        obj = StockDb(Product = pdct, Quantity = qty, Cost_price = cp, Retail_price = rp, Purchase_date = p_date, Expiry_date = e_date )
        obj.save()
        return redirect(add_stock)


def add_sale(request):
    return render(request,"add_sale.html" )

def save_sale(request):
    if request.method == "POST":
        name = request.POST.get("cust_name")
        num = request.POST.get("cust_num")
        pdct = request.POST.get("product")
        qty = request.POST.get("quantity")
        amt = request.POST.get("amount")
        date = request.POST.get("sale_date")

        obj = SaleDb(Customer = name , Customer_number = num , Product = pdct, Quantity = qty, Amount = amt, Date = date)
        obj.save()
        return redirect(add_sale)