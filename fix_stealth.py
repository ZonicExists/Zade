import os

with open('bot_modules/commands/stealth.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
skip = False
for line in lines:
    if line.startswith('import json') or line.startswith('from pypresence import AioPresence') or line.startswith('_pypresence: AioPresence = None'):
        continue
    if line.startswith('def load_rpc_state():'):
        skip = True
    if skip:
        if line.startswith('@bot.command') or line.startswith('@bot.group'):
            skip = False
        else:
            continue
            
    if 'global _pypresence' in line:
        continue
        
    if 'if _pypresence:' in line:
        new_lines.append('    try:\n')
        new_lines.append('        from bot_modules.commands.rpc import clear_rpc_presence\n')
        new_lines.append('        await clear_rpc_presence()\n')
        new_lines.append('    except ImportError:\n')
        new_lines.append('        pass\n')
        skip_to_end_of_if = True
        continue
        
    if getattr(globals(), 'skip_to_end_of_if', False):
        if line.strip() == '_pypresence = None':
            skip_to_end_of_if = False
        continue

    new_lines.append(line)

with open('bot_modules/commands/stealth.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)
