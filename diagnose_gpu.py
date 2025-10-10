# # diagnose_gpu.py
# import torch
# import sys
# import subprocess
import os

# def full_gpu_diagnosis():
#     print("🔍 COMPREHENSIVE GPU DIAGNOSIS")
#     print("=" * 60)
    
#     # 1. System Info
#     print("1. SYSTEM INFORMATION:")
#     print(f"   Python: {sys.version}")
#     print(f"   PyTorch: {torch.__version__}")
#     print(f"   CUDA Available: {torch.cuda.is_available()}")
    
#     # 2. CUDA Info
#     print("\n2. CUDA INFORMATION:")
#     if torch.cuda.is_available():
#         print(f"   CUDA Version: {torch.version.cuda}")
#         print(f"   GPU Device: {torch.cuda.get_device_name(0)}")
#         print(f"   GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
#         print(f"   Current Device: {torch.cuda.current_device()}")
#         print(f"   Device Count: {torch.cuda.device_count()}")
#     else:
#         print("   ❌ CUDA not available in PyTorch")
    
#     # 3. Check System CUDA
#     print("\n3. SYSTEM CUDA CHECK:")
#     try:
#         result = subprocess.run(['nvcc', '--version'], capture_output=True, text=True, shell=True)
#         if result.returncode == 0:
#             print(f"   ✅ nvcc found: {result.stdout.split('release')[-1].split(',')[0].strip()}")
#         else:
#             print("   ❌ nvcc not found")
#     except:
#         print("   ❌ nvcc check failed")
    
#     # 4. Check NVIDIA Driver
#     print("\n4. NVIDIA DRIVER CHECK:")
#     try:
#         result = subprocess.run(['nvidia-smi'], capture_output=True, text=True, shell=True)
#         if result.returncode == 0:
#             print("   ✅ NVIDIA-SMI working")
#             # Extract driver version
#             for line in result.stdout.split('\n'):
#                 if 'Driver Version' in line:
#                     print(f"   {line.strip()}")
#         else:
#             print("   ❌ NVIDIA-SMI failed")
#     except:
#         print("   ❌ NVIDIA-SMI not available")
    
#     # 5. Environment Variables
#     print("\n5. ENVIRONMENT VARIABLES:")
#     cuda_path = os.environ.get('CUDA_PATH', 'Not set')
#     print(f"   CUDA_PATH: {cuda_path}")
    
#     # 6. Test GPU Operations
#     print("\n6. GPU OPERATIONS TEST:")
#     if torch.cuda.is_available():
#         try:
#             # Test 1: Simple tensor
#             x = torch.tensor([1.0, 2.0, 3.0]).cuda()
#             print("   ✅ Simple tensor to GPU: PASSED")
            
#             # Test 2: Matrix multiplication
#             a = torch.randn(100, 100).cuda()
#             b = torch.randn(100, 100).cuda()
#             c = torch.matmul(a, b)
#             print("   ✅ GPU Matrix multiplication: PASSED")
            
#             # Test 3: Memory allocation
#             large_tensor = torch.randn(1000, 1000).cuda()
#             print(f"   ✅ Large tensor allocation: PASSED")
            
#         except Exception as e:
#             print(f"   ❌ GPU operations failed: {e}")
#     else:
#         print("   ❌ Skipping GPU tests (CUDA not available)")
    
#     # 7. PyTorch Build Info
#     print("\n7. PyTorch BUILD INFORMATION:")
#     print(f"   Built with CUDA: {torch.cuda.is_built()}")
    
#     # 8. Recommendations
#     print("\n8. RECOMMENDATIONS:")
#     if not torch.cuda.is_available():
#         print("   ❌ PyTorch cannot detect GPU")
#         print("   💡 Possible solutions:")
#         print("      - Reinstall PyTorch with correct CUDA version")
#         print("      - Check CUDA_PATH environment variable")
#         print("      - Update NVIDIA drivers")
#         print("      - Verify GPU is not being used by another process")

# if __name__ == "__main__":
#     full_gpu_diagnosis()
    

# import torch
# import sys

# print("=== CUDA Diagnosis ===")
# print(f"Python version: {sys.version}")
# print(f"PyTorch version: {torch.__version__}")
# print(f"CUDA available: {torch.cuda.is_available()}")
# print(f"CUDA version: {torch.version.cuda if torch.cuda.is_available() else 'N/A'}")
# print(f"Number of GPUs: {torch.cuda.device_count()}")
# print(f"Current device: {torch.cuda.current_device() if torch.cuda.is_available() else 'N/A'}")

# if torch.cuda.is_available():
#     for i in range(torch.cuda.device_count()):
#         print(f"GPU {i}: {torch.cuda.get_device_name(i)}")
#         print(f"  Memory: {torch.cuda.get_device_properties(i).total_memory / 1e9:.1f} GB")

# print(f"\nCUDA_PATH: {os.environ.get('CUDA_PATH', 'Not set')}")
# print(f"CUDA_PATH_V12_1: {os.environ.get('CUDA_PATH_V12_1', 'Not set')}")
# print(f"CUDA_PATH_V13_0: {os.environ.get('CUDA_PATH_V13_0', 'Not set')}")
# print(f"PATH contains CUDA: {'CUDA' in os.environ.get('PATH', '')}")


# check_gpu.py
import subprocess
import sys

def check_gpu_status():
    print("=== GPU Hardware & Driver Check ===")
    
    # Try nvidia-smi
    try:
        result = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ nvidia-smi is working")
            print("GPU Information:")
            lines = result.stdout.split('\n')
            for i, line in enumerate(lines[:20]):  # First 20 lines
                if line.strip():
                    print(f"  {line}")
        else:
            print("❌ nvidia-smi failed")
            print(f"Error: {result.stderr}")
    except FileNotFoundError:
        print("❌ nvidia-smi not found - NVIDIA drivers not installed properly")
    except subprocess.TimeoutExpired:
        print("❌ nvidia-smi timed out - Driver issues")
    except Exception as e:
        print(f"❌ nvidia-smi error: {e}")

if __name__ == "__main__":
    check_gpu_status()