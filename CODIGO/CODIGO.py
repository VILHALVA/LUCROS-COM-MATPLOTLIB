import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider

preco_inicial = 100.0
custo_inicial = 60.0
vendas_iniciais = 1000
crescimento_inicial = 10.0  
anos_iniciais = 5

fig, ax = plt.subplots(figsize=(8,5))
plt.subplots_adjust(left=0.1, bottom=0.35)
ax.set_title("Lucro Estimado nos Próximos Anos")
ax.set_xlabel("Ano")
ax.set_ylabel("Lucro Estimado (R$)")
line, = ax.plot([], [], marker='o', linestyle='-', color='green')
ax.grid(True)

ax_preco = plt.axes([0.2, 0.25, 0.65, 0.03])
ax_custo = plt.axes([0.2, 0.20, 0.65, 0.03])
ax_crescimento = plt.axes([0.2, 0.15, 0.65, 0.03])
ax_anos = plt.axes([0.2, 0.10, 0.65, 0.03])

slider_preco = Slider(ax_preco, 'Preço', 1.0, 500.0, valinit=preco_inicial)
slider_custo = Slider(ax_custo, 'Custo Unitário', 0.1, 500.0, valinit=custo_inicial)
slider_crescimento = Slider(ax_crescimento, 'Crescimento (%)', 0, 50, valinit=crescimento_inicial)
slider_anos = Slider(ax_anos, 'Anos', 1, 20, valinit=anos_iniciais, valstep=1)

def atualizar(val):
    preco = slider_preco.val
    custo = slider_custo.val
    crescimento = slider_crescimento.val / 100
    anos = int(slider_anos.val)
    
    anos_array = np.arange(1, anos+1)
    vendas_anuais = vendas_iniciais * ((1 + crescimento) ** (anos_array - 1))
    lucro_estimado = (preco - custo) * vendas_anuais
    
    line.set_data(anos_array, lucro_estimado)
    ax.set_xlim(1, max(anos_array))
    ax.set_ylim(0, max(lucro_estimado)*1.1)
    
    for txt in ax.texts:
        txt.remove()
    
    for i, lucro in enumerate(lucro_estimado):
        ax.text(anos_array[i], lucro + max(lucro_estimado)*0.02, f"R${lucro:,.2f}", ha='center')
    
    fig.canvas.draw_idle()

slider_preco.on_changed(atualizar)
slider_custo.on_changed(atualizar)
slider_crescimento.on_changed(atualizar)
slider_anos.on_changed(atualizar)

atualizar(None)
plt.show()
