import os
import sys

TEXT = "Neighbor's golden retriever stole my left loafer off the porch, returned it thoroughly chewed at 8:47"

def main() -> None:
    out_dir = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = f"{TEXT}\n"
    
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError('validation failed')
    
    primary_path = os.path.join(out_dir, 'entry.txt')
    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except OSError:
            pass
    
    print(f'{primary_path} {len(content)}')

if __name__ == '__main__':
    main()
