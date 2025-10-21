#!/usr/bin/env python3

import click


@click.command()
@click.option(
    "--model", "-m",
    default="models/RetroDiffusionModel.safetensors",
    show_default=True,
    type=click.Path(readable=True),
    help="Path to RetroDiffusion .safetensors file (single-file HF checkpoint).",
)
@click.option("--prompt", "-p", required=True, help="Prompt text.")
@click.option(
    "--output", "-o",
    default="output.png",
    show_default=True,
    type=click.Path(writable=True),
    help="Filename (PNG) for the generated image.",
)
@click.option("--width", "-w", default=512, show_default=True, type=int,
              help="Image width (multiple of 64).")
@click.option("--height", "-h", default=512, show_default=True, type=int,
              help="Image height (multiple of 64).")
@click.option("--steps", "-s", default=30, show_default=True, type=int,
              help="Number of diffusion steps.")
@click.option("--guidance", "-g", default=7.5, show_default=True, type=float,
              help="Classifier-free guidance scale (CFG).")
@click.option("--device", "-d", default="auto",
              show_default=True, help="Device: auto, cuda, mps, cpu.")
def main(model, prompt, output, width, height, steps, guidance, device):
    click.echo(f"Torch init …")
    import torch
    from diffusers import StableDiffusionPipeline
    from diffusers.pipelines.stable_diffusion import StableDiffusionSafetyChecker

    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    click.echo(f"Loading model → {device} …")
    dtype = torch.float16 if device == "cuda" else torch.float32
    pipe = StableDiffusionPipeline.from_single_file(model, torch_dtype=dtype,
                                                    safety_checker=StableDiffusionSafetyChecker.from_pretrained(
                                                        "CompVis/stable-diffusion-safety-checker")
                                                    ).to(device)

    try:
        pipe.enable_xformers_memory_efficient_attention()
    except Exception:
        pass

    click.echo(f"Generating {width}×{height} image …")
    image = pipe(
        prompt,
        width=width,
        height=height,
        num_inference_steps=steps,
        guidance_scale=guidance,
    ).images[0]

    image.save(output)
    click.echo(f"Saved to {output}")


if __name__ == "__main__":
    main()
