import sys
import importlib
import os

def run():
    """
    [Go/Rust 笔记] CLI Entry Point
    类似于 Go 的 `func main()`。
    """
    if len(sys.argv) < 2:
        print("Usage: midea-adk run <agent_script.py>")
        return

    script_path = sys.argv[1]
    
    # 简单的动态加载逻辑
    print(f"[Midea-ADK] CLI: Loading agent from {script_path}...")
    
    # 将当前目录加入 path 以便 import
    sys.path.append(os.getcwd())
    
    try:
        # 去掉 .py 后缀并把路径分隔符换成点
        module_name = script_path.replace("/", ".").replace(".py", "")
        module = importlib.import_module(module_name)
        
        # 约定：脚本必须定义 `agent` 变量
        if hasattr(module, "agent"):
            agent = module.agent
            print("[Midea-ADK] CLI: Agent found. Starting user loop...")
            
            while True:
                user_input = input("\nUser (q to quit): ")
                if user_input.lower() == 'q':
                    break
                
                response = agent.run(user_input)
                print(f"Agent: {response}")
        else:
            print(f"Error: No 'agent' variable found in {script_path}")
            
    except Exception as e:
        print(f"Error running agent: {e}")

if __name__ == "__main__":
    run()
