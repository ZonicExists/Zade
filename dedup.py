import glob
import re

for filepath in glob.glob('bot_modules/commands/*.py'):
    if filepath.endswith('__init__.py'):
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    blocks = []
    current_block = []
    
    for line in lines:
        if line.startswith('@bot.command') or line.startswith('@bot.group') or line.startswith('@txt.command') or line.startswith('@ar.command') or line.startswith('@msg.command') or line.startswith('@rpc.command') or line.startswith('rpc_state =') or line.startswith('bot_modules.typing_enabled ='):
            if current_block:
                blocks.append(current_block)
                current_block = []
        current_block.append(line)
        
    if current_block:
        blocks.append(current_block)
        
    seen_defs = set()
    unique_blocks = []
    
    for block in blocks:
        # Find defs in this block
        defs = [line for line in block if line.startswith('async def ') or line.startswith('def ')]
        if not defs:
            unique_blocks.append(block)
            continue
            
        def_line = defs[0]
        func_name = def_line.split('(')[0].split('def ')[1].strip()
        
        if func_name not in seen_defs:
            seen_defs.add(func_name)
            unique_blocks.append(block)
            
    with open(filepath, 'w', encoding='utf-8') as f:
        for block in unique_blocks:
            f.write(''.join(block))
