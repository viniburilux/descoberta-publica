# Como entra uma história na revista

A revista é um site estático gerado a partir das fichas em `fontes/`. Nada é diagramado à mão.

## A ficha

Cada história é um arquivo `.md` em `fontes/` com os campos:

1. Frente de origem
2. Editoria (a "seção" da revista)
3. Rota (slug da URL)
4. Manchete
5. Descoberta em 1 frase
6. Por que interessa
7. Virada (a frase que fecha o gancho)
8. Números (lista para conferência)
9. Apresentação (chave visual, gráficos, destaque)
10. Link público
11. Fontes
12. Status de aprovação e de distribuição

## A regra da casa

Só entra no site a ficha com `Status de aprovação` contendo "Publicada" ou "Aprovada" **e** link público registrado. O gerador ignora o resto. Sem exceção automática.

## Gerar

```
cd revista
python3 gerar_revista.py
```

Mesma entrada, mesma saída (a geração é determinística). O commit do `index.html` atualizado publica em minutos via GitHub Pages em https://viniburilux.github.io/descoberta-publica/revista/.

## A fila de apuração não fica aqui

As descobertas em investigação (fichas PAC) vivem no repositório privado `auditoria-reversa-esg-territorio`, em `motor-descoberta/descoberta-publica/fichas/`. Só atravessam para cá depois de aprovadas, já no formato de ficha editorial, sem campos privados.
