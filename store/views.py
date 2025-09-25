from django.shortcuts import render
PRODUCTS = [
{
    'id': 1,
    'name': 'Taladro Inalámbrico 18V',
    'price': 'RD$ 3,450.00',
    'slug': 'taladro-inalambrico-18v',
    'short': 'Taladro ligero y potente ideal para el hogar.'
},
{
    'id': 2,
    'name': 'Sierra Circular 1600W',
    'price': 'RD$ 6,200.00',
    'slug': 'sierra-circular-1600w',
    'short': 'Sierra para cortes precisos en madera.'
},
{
    'id': 3,
    'name': 'Kit Llaves Torx (20u)',
    'price': 'RD$ 725.00',
    'slug': 'kit-llaves-torx-20u',
    'short': 'Set completo para mecánica y bricolaje.'
},
]




def home(request):
    featured = PRODUCTS[:3]
    context = {'featured': featured}
    return render(request, 'store/home.html', context)




def productos(request):
    context = {'products': PRODUCTS}
    return render(request, 'store/productos.html', context)




def producto_detail(request, slug):
    product = next((p for p in PRODUCTS if p['slug'] == slug), None)
    if not product:
        return render(request, 'store/producto_detail.html', {'product': None})
    return render(request, 'store/producto_detail.html', {'product': product})


def contacto(request):
    return render(request, 'store/contacto.html')


def acerca(request):
    return render(request, 'store/acerca.html')

