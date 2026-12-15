<p align="center">
  <img src="assets/mpassgenx.png" alt="Ícone do mpassgenx" width="128" />
</p>

# mpassgenx

Gerador de senhas seguras em Python + Tkinter com estética Matrix, feito para ambientes Linux leves (IceWM + X11).

## Recursos atuais
- Interface em Tkinter com chuva de caracteres em `Canvas` e efeito de descriptografia caractere por caractere via `after()`.
- Alertas modais em `tk.Toplevel` e atalhos de teclado.
- Cópia persistente no clipboard do X11 via `xclip`.
- Integração de ícone via `className="mpassgenx"`, `iconphoto()` e `~/.icewm/winoptions`.

## Requisitos
- Python 3.13+ com `python3-tk` e `python3-pil`
- `xclip` (para persistência no clipboard X11)

## Roadmap
- [ ] Evoluir para gerenciador de senhas local com **SQLite**.
- [ ] Derivação de chave mestra com **`scrypt`**.
- [ ] Criptografia autenticada (AEAD) para os registros armazenados, mantendo `*.db` e `*.sqlite*` fora do Git.
