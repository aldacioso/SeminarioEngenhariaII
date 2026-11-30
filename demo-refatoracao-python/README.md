# Demonstração: refatoração e Clean Code

Material da demonstração ao vivo do seminário de Engenharia de Software II (Tema 3). O exemplo usa um sistema fictício de biblioteca para mostrar como melhorar a organização do código sem alterar o comportamento observado.

## O que o programa faz

Calcula multas por atraso e pode exibir um recibo. As regras fictícias são:

- livros: R$ 1,00 por dia;
- revistas: R$ 0,50 por dia;
- DVDs: R$ 2,00 por dia;
- cada item tem multa máxima de R$ 20,00;
- professores pagam metade;
- tipos de item desconhecidos e itens sem atraso não geram multa.

## Executar

É necessário Python 3.10 ou mais recente. O projeto usa apenas a biblioteca padrão do Python, sem dependências externas.

Na pasta `demo-refatoracao-python`, execute:

```bash
python -m unittest -v
python exemplo.py
```

O primeiro comando executa os 9 testes; o segundo imprime um recibo de exemplo. No Windows, use `py` no lugar de `python`, se esse for o comando instalado.

## Roteiro da refatoração

O arquivo `biblioteca.py` começa com a versão original: nomes pouco claros, código morto e cálculo de multa duplicado entre a geração do recibo e o cálculo do total. Os testes registram o comportamento esperado antes das mudanças.

| Etapa | Arquivo de referência | Mudança demonstrada |
| --- | --- | --- |
| 0 | `etapas/0_original.py` | Versão inicial, com nomes curtos, variável não usada e lógica repetida. |
| 1 | `etapas/1_renomear.py` | Renomear variáveis e funções para explicitar sua intenção; remover código morto. |
| 2 | `etapas/2_extrair_funcao.py` | Extrair o cálculo para `calcular_multa_do_item`. |
| 3 | `etapas/3_remover_duplicacao.py` | Reutilizar o cálculo do item nas duas operações e centralizar o teto. |
| 4 | `etapas/4_constantes_e_guardas.py` | Nomear as regras com constantes, usar uma tabela de tarifas e simplificar condições com uma cláusula de guarda. |
| 5 | `etapas/5_final.py` | Separar o cálculo das multas da montagem do recibo. |

Os arquivos em `etapas/` são referências para ensaio ou recuperação. Durante a demonstração, faça as alterações em `biblioteca.py`, sem editar `test_biblioteca.py` nem os modelos. Rode os testes antes de começar e depois de cada etapa:

```bash
python -m unittest -v
```

As etapas 1 a 5 preservam as nove verificações existentes, que cobrem tarifas, teto por item, desconto para professores, itens sem multa e formato do recibo. A refatoração deve manter esses resultados enquanto torna as responsabilidades e regras mais fáceis de localizar.

### Passo a passo

Comece na pasta `demo-refatoracao-python` e abra `biblioteca.py`. Confirme que a versão inicial está ativa. Antes de editar, execute `python -m unittest -v`; os 9 testes devem passar. Se precisar restaurar o início, copie `etapas/0_original.py` sobre `biblioteca.py`.

1. **Renomeie e remova código morto**
   - Use F2 para renomear `fmt` para `formatar_moeda`.
   - Renomeie `e` para `emprestimo`, `t` para `total`, `r` para `recibo`, `x` para `item` e `v` para `multa`.
   - Faça as renomeações nas duas funções: `gerar_recibo` e `total_devido`.
   - Troque o laço com índice por `for item in emprestimo.itens` e use `item` diretamente.
   - Apague a variável `hoje`, o `from datetime import date` e a linha comentada `# v = v - 1`.
   - Confira que o recibo continua sendo montado e que as multas são somadas.
   - Rode `python -m unittest -v`; os 9 testes devem passar.

2. **Extraia o cálculo de uma multa**
   - Em `gerar_recibo`, selecione o bloco de cálculo iniciado por `multa = 0`, incluindo as condições por tipo, o teto de R$ 20 e o desconto para professor.
   - Use Ctrl+. e escolha a ação para extrair uma função ou método oferecida pelo editor.
   - Nomeie a função `calcular_multa_do_item` e passe `item` e `emprestimo.usuario` como parâmetros.
   - Substitua o bloco original por uma chamada à função extraída.
   - Faça a função retornar `multa`; mantenha no laço do recibo a soma do valor e a formatação de cada linha.
   - Rode `python -m unittest -v`.

3. **Remova a duplicação**
   - Em `total_devido`, apague o cálculo repetido da multa.
   - Para cada item, chame `calcular_multa_do_item(item, emprestimo.usuario)` e some o resultado em `total`.
   - Na função extraída, remova as três verificações repetidas do teto.
   - Depois de calcular a tarifa, aplique o teto uma vez: `multa = min(multa, 20)`.
   - Rode `python -m unittest -v`.

4. **Dê nomes às regras e simplifique as condições**
   - No início do arquivo, crie `MULTA_POR_DIA` com as tarifas de livro, revista e DVD.
   - Crie também `MULTA_MAXIMA_POR_ITEM = 20` e `DESCONTO_PROFESSOR = 0.5`.
   - Na função de cálculo, substitua os três ramos por uma consulta à tabela `MULTA_POR_DIA`.
   - Use uma cláusula de guarda para retornar zero se `item.dias_atraso <= 0` ou se `item.tipo` não estiver na tabela.
   - Calcule a multa, aplique `MULTA_MAXIMA_POR_ITEM` e, para professores, aplique `DESCONTO_PROFESSOR`.
   - Rode `python -m unittest -v`.

5. **Separe cálculo e apresentação do recibo**
   - Crie `calcular_multas(emprestimo)` para retornar pares `(item, multa)` calculados com `calcular_multa_do_item`.
   - Faça `total_devido` somar as multas dessa lista.
   - Em `gerar_recibo`, comece uma lista de linhas com o nome do usuário.
   - Acrescente uma linha formatada para cada item e finalize com o total.
   - Una as linhas com `"\n".join(linhas)`.
   - Rode `python -m unittest -v` pela última vez.

Depois de cada etapa, compare o resultado com o arquivo de mesmo número em `etapas/` se precisar conferir a estrutura esperada. Para avançar rapidamente ou se a edição ao vivo falhar, copie o arquivo da etapa correspondente para `biblioteca.py` e execute os testes novamente. Para voltar ao início, use `etapas/0_original.py`.

### Conferência final

Execute `python -m unittest -v` e confirme que os 9 testes passam. Em seguida, rode `python exemplo.py` e confira o recibo impresso. Para demonstrar que os testes detectam uma mudança de regra, altere temporariamente `MULTA_MAXIMA_POR_ITEM` de `20` para `25`: os testes do teto e do recibo devem falhar. Restaure o valor para `20` e rode os testes novamente.

## Arquivos

| Arquivo ou pasta | Conteúdo |
| --- | --- |
| `biblioteca.py` | Código trabalhado durante a demonstração. |
| `test_biblioteca.py` | Nove testes automatizados para o comportamento do exemplo. |
| `modelos.py` | Classes `Usuario`, `Item` e `Emprestimo`. |
| `exemplo.py` | Dados de exemplo e impressão de um recibo. |
| `etapas/` | Versões de referência das etapas da refatoração. |
| `.vscode/` | Sugestões e configurações do VS Code para a demonstração. |

## Uso no VS Code

Abra a pasta `demo-refatoracao-python`. As extensões Python e Pylance ajudam a editar e executar o código; SonarLint pode ser usado para observar alertas de qualidade. Para renomear um símbolo, use F2. Para procurar ações de refatoração, use Ctrl+.; as opções disponíveis dependem das extensões instaladas.

