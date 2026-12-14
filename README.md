# FinK

App de finanças e metas do casal. Entradas e saídas, bancos, contas a pagar, contas e salários fixos, meta de investimento e metas financeiras.

## Instalar no celular (Android)

1. Abra **Releases** deste repositório no celular e baixe o `FinK.apk` da versão mais recente.
2. Toque no arquivo baixado. Se o Android pedir, permita instalar apps desta fonte.
3. Abra o FinK e digite o código da família (uma vez só).

Link direto para a versão mais recente: https://github.com/iklaus09-sageguy/FinK/releases/latest/download/FinK.apk

## Lançar pelo Claude Duet

Veja [DUET.md](DUET.md): o Duet usa as funções `fink.lancar`, `fink.pagar_conta`, `fink.desfazer` e `fink.resumo` pelo conector do Supabase.

## Como funciona

- O app é uma página web (`www/index.html`) empacotada com Capacitor.
- Os dados ficam no Supabase, num esquema chamado `fink`, trancado. O app só acessa por funções que exigem o código da família.
- Cada push na branch `main` compila um APK novo no GitHub e publica em Releases. A chave de assinatura é fixa, então dá para instalar por cima da versão anterior.

## Formato dos dados (para lançar por fora do app)

Tabela `fink.docs (collection, id, data jsonb)`. Valores em **centavos**.

- `tx`: `type` ("in" ou "out"), `amount`, `desc`, `accountId`, `category`, `date` (AAAA-MM-DD), `who` ("a", "b" ou ""), `src` ("duet" quando veio do Duet), `createdAt` (ms)
- `accounts`: `name`, `opening`, `color`, `createdAt`
- `bills`: `name`, `amount`, `kind` ("monthly", "installment", "once"), `locked`, `nextDue`, `dueDay`, `total`, `paid`, `active`, `accountId`, `category`
- `incomes`: `name`, `amount`, `nextDate`, `day`, `locked`, `accountId`, `category`, `active`
- `goals`: `name`, `target`, `saved`, `deadline`
- `config/main`: `a`, `b`, `invest`

O saldo de cada banco é calculado: `opening` mais entradas menos saídas do banco.
