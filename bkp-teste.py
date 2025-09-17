import telnetlib3
import asyncio
from datetime import datetime
import os
import sys

switches_file = "switches.txt"
backup_dir = os.path.join(os.getcwd(), "backup")
os.makedirs(backup_dir, exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Lê switches
switches = []
try:
    with open(switches_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                try:
                    ip, password = line.split(",")
                    switches.append((ip.strip(), password.strip()))
                except ValueError:
                    print(f"[AVISO] Linha inválida ignorada: {line}")
except FileNotFoundError:
    print(f"[ERRO] Arquivo '{switches_file}' não encontrado.")
    sys.exit(1)


async def backup_switch(ip, password):
    try:
        print(f"Conectando ao switch {ip}...")
        reader, writer = await asyncio.wait_for(
            telnetlib3.open_connection(ip, 23),
            timeout=10
        )

        # Login
        await reader.readuntil(b"Password:")  # bytes
        writer.write(password + "\n")        # string
        await asyncio.sleep(1)

        # Envia comando
        writer.write("display current-configuration\n")
        await asyncio.sleep(1)

        output = ""
        while True:
            try:
                # Lê até "---- More ----"
                chunk = await asyncio.wait_for(reader.readuntil(b"---- More ----"), timeout=2)
                output += chunk.decode("utf-8").replace("---- More ----", "")
                writer.write(" ")  # envia espaço
                await asyncio.sleep(0.2)
            except asyncio.TimeoutError:
                # Timeout: provavelmente terminou, pega resto
                chunk = await reader.read(1024)
                output += chunk
                if ">" in chunk or "]" in chunk:
                    break

        # Extrai hostname
        writer.write("\n")
        await asyncio.sleep(0.5)
        prompt = await reader.read(1024)
        hostname = "switch"
        prompt_str = prompt.strip()
        if ">" in prompt_str:
            hostname = prompt_str.split(">")[0].strip()
        elif "]" in prompt_str:
            hostname = prompt_str.split("]")[0].strip()

        # Nome de arquivo seguro
        safe_hostname = "".join(c if c.isalnum() or c in "-_" else "_" for c in hostname)
        filename = os.path.join(backup_dir, f"{safe_hostname}_{timestamp}.txt")

        with open(filename, "w", encoding="utf-8", errors="replace") as f:
            f.write(output)

        print(f"[OK] Backup de {hostname} salvo em {filename}")

        writer.write("quit\n")
        writer.close()

    except asyncio.TimeoutError:
        print(f"[ERRO] Timeout ao conectar em {ip}")
    except Exception as e:
        print(f"[ERRO] Falha ao conectar em {ip}: {e}")


async def main():
    tasks = [backup_switch(ip, pwd) for ip, pwd in switches]
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
