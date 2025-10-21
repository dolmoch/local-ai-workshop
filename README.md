# Installing workshop prerequisites

1. Clone this repository
2. Create a virtual environment
   ```shell
   python -m venv venv
   . venv/bin/activate
   ```
3. Install the ollama tool through https://ollama.com or via your package manager.
   * **Note:** some package managers split versions for various GPU. For example, in Arch Linux: `ollama` = cpu only, 
`ollama-cuda` = nvidia, `ollama-rocm` = amd.
4. Download the ollama models.
   1. Run ollama server
      ```shell 
      ollama serve
      ```
   1. Pull the basic models (8 GB total)
      ```shell
      ollama pull qwen3
      ollama pull gemma3
      # test the models
      echo hello | ollama run qwen3
      echo hello | ollama run gemma3
      ```
   1. If your computer has at least 32 GB ram and/or 8 GB vram, you can also get the more beefy models (+26 GB)
      ```shell
      ollama pull qwen3:30b-a3b-q4_K_M
      ollama pull gemma3:12b
      # test the models
      echo hello | ollama run qwen3:30b-a3b-q4_K_M
      echo hello | ollama run gemma3:12b
      ```
5. Install python dependencies (small download)
   1. If you have the `uv` tool
      ```shell
      uv pip install -r requirements.txt
      ```
   1. Otherwise use standard `pip`
      ```shell
      pip install -r requirements.txt
      ```
6. Optional: Install `tesseract` for live image OCR. If you can't install it, you can use the pre-converted text files instead.

For image generation (diffusion model) - **only** if you have 32 GB ram and/or 8 GB vram:
1. Create directory for models
   ```shell
   mkdir models
   ```
2. Download `RetroDiffusionModel.safetensors` from https://huggingface.co/LostMedia/RetroDiffusion/tree/main (2GB)
   * Place it into the new `models` directory in the project (not ollama models)
3. Install Torch library and dependencies (Torch, 4 GB)
   1. If you have the `uv` tool
      ```shell
      uv pip install -r requirements-torch.txt
      ```
   1. Otherwise use standard `pip`
      ```shell
      pip install -r requirements-torch.txt
      ```

# Low-bandwidth installation (at venue)

1. Clone this repository
2. Create a virtual environment
   ```shell
   python -m venv venv
   . venv/bin/activate
   ```
3. Install the ollama tool through https://ollama.com or via your package manager.
   * **Note:** some package managers split versions for various GPU. For example, in Arch Linux: `ollama` = cpu only, 
`ollama-cuda` = nvidia, `ollama-rocm` = amd.
4. Copy the ollama models from flash disk
   1. Run ollama server once and stop it
      ```shell 
      ollama serve
      # wait, then press ctrl-c
      ```
   1. Locate your ollama directory
      * Linux/Mac: `~/.ollama`
      * Windows: `C:\users\%username%\.ollama`
   1. Copy the basic models (8 GB total)
      * Unpack `ollama-basic.tar` to your ollama directory (merge models from tar with your models sub-dir)
         ```shell
         cd ~/.ollama ; tar xvvf /path/to/ollama-basic.tar
         ```
   1. If your computer has at least 32 GB ram and/or 8 GB vram, you can also copy the bigger models (+26 GB)
      * Unpack `ollama-large.tar` to your ollama directory (merge models from tar with your models sub-dir)
         ```shell
         cd ~/.ollama ; tar xvvf /path/to/ollama-large.tar
         ``` 
   1. Run ollama server and test
      ```shell 
      ollama serve
      # test the basic models
      echo hello | ollama run qwen3
      echo hello | ollama run gemma3
      # test the larger models (if available)
      echo hello | ollama run qwen3:30b-a3b-q4_K_M
      echo hello | ollama run gemma3:12b
      ```
5. Install python dependencies (small download)
   1. If you have the `uv` tool
      ```shell
      uv pip install -r requirements.txt
      ```
   1. Otherwise use standard `pip`
      ```shell
      pip install -r requirements.txt
      ```
6. Optional: Install `tesseract` for live image OCR. If you can't install it, you can use the pre-converted text files instead.

For image generation (diffusion model) - **only** if you have 32GB ram and/or 8GB vram:
1. Create directory for models
   ```shell
   mkdir models
   ```
2. Copy `RetroDiffusionModel.safetensors` into the new `models` directory directory in the project (not ollama models) (2GB)
3. Install python dependencies if bandwidth allows (Torch, 4 GB)
   1. If you have the `uv` tool
      ```shell
      uv pip install -r requirements-torch.txt
      ```
   1. Otherwise use standard `pip`
      ```shell
      pip install -r requirements-torch.txt
      ```

# Licensing

Example scripts and tools in this repository are authored by Michal Svoboda. They may be re-used under the 
**Apache 2.0 license** (see [LICENSE.txt](license/LICENSE.txt)).

Third party works are credited and distributed according to their license terms (see [CREDITS.md](license/CREDITS.md)).
