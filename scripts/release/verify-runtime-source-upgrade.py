#!/usr/bin/env python3
"""Prove an immutable signed runtime can update to the candidate in place."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import secrets
import shutil
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
CAPABILITY_TOOL = ROOT / "scripts/release/verify-runtime-capability.py"
SOURCE_VERSION = "1.6.0"
SOURCE_COMMIT = "b48057184752c912e4ae9b3a474374704d896073"
SOURCE_CATALOG_SHA256 = "f20578206578901c9a28486c28e2a6f8c2e7974bad4ec314d55a3bcba53e1b39"
SOURCE_BUNDLE_SHA256 = {
    "amd64": "865a6054f0fbddd213fe5f2e2578de5da8bc4453f322a991003516cc1bd9cadc",
    "arm64": "60f0a7a97433778ac89e17bab90ef6e83566159649697f90e2f5918afd17c2ec",
}
TARGET_SOURCES = {
    "1.6.1": ("1.6.0",),
    "1.6.2": ("1.6.0", "1.6.1"),
    "1.6.3": ("1.6.0", "1.6.1", "1.6.2"),
    "1.6.4": ("1.6.0", "1.6.1", "1.6.2", "1.6.3"),
    "1.6.5": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4"),
    "1.6.6": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5"),
    "1.6.7": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5", "1.6.6"),
    "1.6.8": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5", "1.6.6", "1.6.7"),
    "1.6.9": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5", "1.6.6", "1.6.7", "1.6.8"),
    "1.7.0": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5", "1.6.6", "1.6.7", "1.6.8", "1.6.9"),
    "1.7.1": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5", "1.6.6", "1.6.7", "1.6.8", "1.6.9", "1.7.0"),
    "1.7.2": ("1.6.0", "1.6.1", "1.6.2", "1.6.3", "1.6.4", "1.6.5", "1.6.6", "1.6.7", "1.6.8", "1.6.9", "1.7.0", "1.7.1"),
}
SOURCE_RELEASES = {
    "1.7.1": {
        "source_commit": "3a84040cde75fd1d0d7876b6bc184483c65defc4",
        "catalog_sha256": "bd42e6cc422d4d893d25cf3d1365b0059fd5a159a5ab2bb0a560fd6533ce609a",
        "bundles": {
            "amd64": "e7da8eaea7a9750e1f6462e20f39848cc66be57908e8d09a7723d3a01722b3c3",
            "arm64": "98ac5d749fd0b90e8bc79ca6456e739f29e123ae8c8db3a09b57ffc4d6bc9314"
        }
    },
    "1.7.0": {
        "source_commit": "9c4b2d1583633d3b894c42477962ce2eb861777a",
        "catalog_sha256": "362e04fa1364406234e6d7fd38c5d7fe1e8672fbd111d356ee094d158aa073c9",
        "bundles": {
            "amd64": "4587f464a924e67e5d7e60806042ffc17c18aea3925f0e5860b363d2077bc64b",
            "arm64": "be5a17790a96859f805d76e35af541dc085f4dcd68fd92bfff47b2cf143d090a"
        }
    },
    "1.6.9": {
        "source_commit": "0e670ed61849ebdb613cc985573aeba14aee1e10",
        "catalog_sha256": "25c6847a1af146d9a145ddf181441b530d2ca295cd8f168d3e1f4ab6d3639065",
        "bundles": {
            "amd64": "b56a8012f8833467df0ce582a39fee4807122c4d0c428fff7352052e50c6a0a2",
            "arm64": "8a9d5b96de9b87c9d23d88e94d71fac248d6cd1c03a9df5349871c886d92df5f",
        },
    },
    "1.6.8": {
        "source_commit": "de4e5393ec466e28a506cf59b825030222974c13",
        "catalog_sha256": "d3266aca192907c58564ec834983d092ecf2b31e667e6a7ee1d00d471ff109a2",
        "bundles": {
            "amd64": "dfcbe6b45f3eadc592a0bad706c4f27e7082ac75d4f287e07bbf268641aad999",
            "arm64": "1d5becff87ca7aed73f3a90a367df5ae75be676b6b006086f645eebf08bd2431",
        },
    },
    "1.6.7": {
        "source_commit": "97525b9e3e3c05f91afa93703c5c420d9a84a06c",
        "catalog_sha256": "bf60db03d20a2c50089b58bbb0698fa8df401f6ac98ba181920202f31ad2ce35",
        "bundles": {
            "amd64": "5b0be34e4139458bbfc5573d5c3193c61f2704695ad5607972273e378b128ce0",
            "arm64": "d98bf325f271a4bbe9df4f757236f5373744784692c814c1346463e17be2fe42",
        },
    },
    "1.6.6": {
        "source_commit": "2764b98f7b95a778162e844a1b31b81d7f149386",
        "catalog_sha256": "9ec403c0feca7bee0582129a4028796a631c02634b3b6afea9f84f9527106805",
        "bundles": {
            "amd64": "dabd2fb286a006f6fc18f2a103ed8b2d683780cb60a6da39eb228d90b9e3c193",
            "arm64": "63a859510b53b7cbb4e934a404bfea67a0a63ce05abce1ddb35b967e69c1e301",
        },
    },
    "1.6.5": {
        "source_commit": "efa510f0ea9c5b436fc996171fb0be91143fbdf9",
        "catalog_sha256": "756d9b66dacd098df9eef1d000bf56f58a3c24e0f85523bccde4852476cd0ba2",
        "bundles": {
            "amd64": "7299eb70a90d6059159d91f355517915814d97c4d766b6ed84ad0086f2f8fe6a",
            "arm64": "f360e8c083eec1dc64be7b1c00bb39e8ccac0cc768bd429bc98bfcd3c287696d",
        },
    },
    "1.6.4": {
        "source_commit": "80b25765c88b6a8a20308adbcca97dea3efe944f",
        "catalog_sha256": "325bf2d3c205b4cc96f2c338d86083aed134b038834c256f9af1dcce3378b286",
        "bundles": {
            "amd64": "4cd38ffa94e2746523bf7499acfe57e0306f4d7c0cba82536aabb20ac88de451",
            "arm64": "ae65f667907226a8979463a4ca9b0a8019d4e6c030406c8f9291656f55b64a1c",
        },
    },
    "1.6.3": {
        "source_commit": "5318c64df0bf059a107c98ee127145b2b1007cb1",
        "catalog_sha256": "ced805957f5414f73678643c0458aae4f2c1a0c6ecaf2c6c52a7e1ef922f3454",
        "bundles": {
            "amd64": "b6f44cc9b1a3f8277382c9d18fae29b3dea401da3e5bc41ae448ff9b90fa7e6c",
            "arm64": "8107bd8615c5ff72248adfe719049b5d8c65587e858dc89781038950bb3e2772",
        },
    },
    "1.6.2": {
        "source_commit": "453deb679c6dfd67ff98437d3f96b76183cff3cb",
        "catalog_sha256": "37e91da9638adea1b9a758642c1f97e83888c4da64b1877cbc7dbd494376c4c9",
        "bundles": {
            "amd64": "857089fe638de2b1379a23cba79f24786611f083ef93f1b2de4dda2b919b3637",
            "arm64": "cbd8f030d03fb2c5432abf1f8fa25cfa332d795e8ec746020fe034850cb8f4bb",
        },
    },
    "1.6.0": {
        "source_commit": SOURCE_COMMIT,
        "catalog_sha256": SOURCE_CATALOG_SHA256,
        "bundles": SOURCE_BUNDLE_SHA256,
    },
    "1.6.1": {
        "source_commit": "f2e2943097451480bb11ec926bafb1be5ca5fbdc",
        "catalog_sha256": "fd8cf8110c997a5259eb9f19023498dde4bc148e3785352abc1b7912cbfa9c34",
        "bundles": {
            "amd64": "2da567d8b3554b156b5f8a8916f539fddce94bec27cf75c6c3460342f76c5b7a",
            "arm64": "a027707047a04dc5f0e52d1c50e3595f136a96b56e7efcfdce731802b8e925cd",
        },
    },
}
SHA40 = re.compile(r"[0-9a-f]{40}")


def _load():
    spec = importlib.util.spec_from_file_location(
        "runtime_source_capability", CAPABILITY_TOOL
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the runtime capability verifier.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tool = _load()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def identity(container: str, *, image_id: str, manifest_digest: str) -> dict[str, str]:
    current_container = tool.run(
        ["docker", "inspect", "--format", "{{.Id}}", container]
    ).stdout.strip()
    current_image = tool.run(
        ["docker", "inspect", "--format", "{{.Image}}", container]
    ).stdout.strip()
    if current_image != image_id or re.fullmatch(r"[0-9a-f]{64}", current_container) is None:
        raise tool.CapabilityError("Container or image identity changed.")
    return {
        "container_id": current_container,
        "image_id": current_image,
        "manifest_digest": manifest_digest,
    }


def selected_status(
    container: str,
    client: Any,
    *,
    version: str,
    descriptor: dict[str, Any],
    inventory: dict[str, Any],
    completed_job: dict[str, Any] | None,
) -> dict[str, Any]:
    return tool.capture_selected_operational_state(
        container,
        client,
        descriptor=descriptor,
        inventory=inventory,
        version=version,
        completed_job=completed_job,
    )


def qualify(args: argparse.Namespace) -> dict[str, Any]:
    source_version = args.source_version
    source_release = SOURCE_RELEASES[source_version]
    source_commit = source_release["source_commit"]
    architecture = tool.native_architecture(args.architecture)
    if sha256_file(args.source_catalog) != source_release["catalog_sha256"]:
        raise tool.CapabilityError(f"The v{source_version} source catalog digest is not immutable.")
    source_bundles = {
        "amd64": args.source_amd64_bundle.resolve(),
        "arm64": args.source_arm64_bundle.resolve(),
    }
    for name, path in source_bundles.items():
        if sha256_file(path) != source_release["bundles"][name]:
            raise tool.CapabilityError(
                f"The v{source_version} {name} runtime bundle digest is not immutable."
            )
    source_catalog_bytes, _source_release, source_variants = tool.verify_assets(
        args.source_catalog.resolve(),
        source_bundles,
        version=source_version,
        source_commit=source_commit,
    )
    target_bundles = {
        "amd64": args.target_amd64_bundle.resolve(),
        "arm64": args.target_arm64_bundle.resolve(),
    }
    target_catalog_bytes, _target_release, target_variants = tool.verify_assets(
        args.target_catalog.resolve(),
        target_bundles,
        version=args.target_version,
        source_commit=args.target_commit,
    )
    source_descriptor = source_variants[architecture]["runtime_descriptor"]
    target_descriptor = target_variants[architecture]["runtime_descriptor"]
    _, source_inventory = tool.load_signed_dependency_inventory(
        source_bundles[architecture], source_descriptor
    )
    _, target_inventory = tool.load_signed_dependency_inventory(
        target_bundles[architecture], target_descriptor
    )
    reference, manifest_digest, image_id, _index, _inspection = tool.pinned_native_image(
        args.image_repository, args.image_index_digest, architecture
    )
    prefix = f"cw-runtime-chain-{architecture}-{secrets.token_hex(5)}"
    resources = tool.DockerResources(prefix)
    root = Path(tempfile.mkdtemp(prefix=prefix + "-"))
    app = resources.container("app")
    feed = resources.container("feed")
    receipt: dict[str, Any] = {
        "schema": 1,
        "status": "running",
        "evidence_kind": "native",
        "architecture": architecture,
        "source_application_version": source_version,
        "source_commit": source_commit,
        "target_application_version": args.target_version,
        "target_commit": args.target_commit,
        "source_catalog_sha256": hashlib.sha256(source_catalog_bytes).hexdigest(),
        "target_catalog_sha256": hashlib.sha256(target_catalog_bytes).hexdigest(),
        "source_runtime_generation_id": source_descriptor["generation_id"],
        "target_runtime_generation_id": target_descriptor["generation_id"],
        "image_index_digest": args.image_index_digest,
        "image_manifest_digest": manifest_digest,
    }
    try:
        ca_path, _cert, _key = tool.create_tls_material(root)
        active_catalog = root / "active-runtime-catalog.json"
        shutil.copyfile(args.source_catalog, active_catalog)
        routes = {tool.DEFAULT_CATALOG_URL: active_catalog}
        for variants, bundles in (
            (source_variants, source_bundles),
            (target_variants, target_bundles),
        ):
            for name in ("amd64", "arm64"):
                routes[variants[name]["bundle_url"]] = bundles[name]
        staged_routes = tool.write_feed(root, routes)
        network = resources.create_network()
        volume = resources.create_volume()
        tool.seed_synthetic_rbac_settings(reference, volume)
        tool.run([
            "docker", "run", "-d", "--name", feed, "--label", tool.LABEL,
            "--network", network, "--network-alias", "github.com",
            "--network-alias", "channelwatch.coderluii.dev",
            "--network-alias", "synthetic-dvr",
            "--mount", f"type=bind,source={root},target=/feed,readonly",
            "--entrypoint", "/usr/local/bin/python", reference, "/feed/feed.py",
        ])
        username, password = "capability-admin", secrets.token_urlsafe(36)
        tool.run([
            "docker", "run", "-d", "--name", app, "--label", tool.LABEL,
            "--network", network, "--platform", f"linux/{architecture}",
            "--mount", f"type=volume,source={volume},target=/config",
            "--mount", f"type=bind,source={ca_path},target=/canary/ca.pem,readonly",
            "--env", "SSL_CERT_FILE=/canary/ca.pem",
            "--env", f"CW_ADMIN_USER={username}",
            "--env", f"CW_ADMIN_PASS={password}",
            "--env", "PUID=1000", "--env", "PGID=1000",
            "-p", "127.0.0.1::8501", reference,
        ])
        client = tool.ApiClient(tool.published_base_url(app), username, password)
        tool.wait_for_image_health(client, args.startup_timeout, "initial readiness")
        client.login()
        before_hashes = tool.persistent_hashes(app)
        before_inventory = tool.image_inventory(app)
        before_identity = identity(
            app, image_id=image_id, manifest_digest=manifest_digest
        )

        source_check, _source_check_artifact = tool.check_update(
            client, args.evidence_json.with_name(f"{args.evidence_json.stem}-source.json"),
            architecture=architecture,
            source_commit=source_commit,
            version=source_version,
            descriptor=source_descriptor,
            bundle_sha256=source_variants[architecture]["bundle_sha256"],
        )
        source_job = tool.apply_once_and_wait(
            client,
            "/api/v1/update/apply",
            version=source_version,
            job_id=secrets.token_hex(16),
            timeout=args.update_timeout,
        )
        tool.wait_for_image_health(client, args.update_timeout, f"v{source_version} readiness")
        source_apply = selected_status(
            app, client, version=source_version, descriptor=source_descriptor,
            inventory=source_inventory, completed_job=source_job,
        )
        tool.run(["docker", "restart", app], timeout=120)
        client.set_base_url(tool.published_base_url(app))
        tool.wait_for_image_health(client, args.startup_timeout, f"v{source_version} restart")
        client.login()
        source_restart = selected_status(
            app, client, version=source_version, descriptor=source_descriptor,
            inventory=source_inventory, completed_job=None,
        )
        published_catalog_sha256 = tool.publish_feed_catalog(
            args.target_catalog, staged_routes[tool.DEFAULT_CATALOG_URL]
        )
        if published_catalog_sha256 != receipt["target_catalog_sha256"]:
            raise tool.CapabilityError("Published feed catalog does not match the signed target.")

        target_check, _target_check_artifact = tool.check_update(
            client, args.evidence_json.with_name(f"{args.evidence_json.stem}-target.json"),
            architecture=architecture,
            source_commit=args.target_commit,
            version=args.target_version,
            descriptor=target_descriptor,
            bundle_sha256=target_variants[architecture]["bundle_sha256"],
        )
        target_job = tool.apply_once_and_wait(
            client,
            "/api/v1/update/apply",
            version=args.target_version,
            job_id=secrets.token_hex(16),
            timeout=args.update_timeout,
        )
        tool.wait_for_image_health(client, args.update_timeout, "candidate readiness")
        target_apply = selected_status(
            app, client, version=args.target_version, descriptor=target_descriptor,
            inventory=target_inventory, completed_job=target_job,
        )
        tool.run(["docker", "restart", app], timeout=120)
        client.set_base_url(tool.published_base_url(app))
        tool.wait_for_image_health(client, args.startup_timeout, "candidate restart")
        client.login()
        target_restart = selected_status(
            app, client, version=args.target_version, descriptor=target_descriptor,
            inventory=target_inventory, completed_job=None,
        )
        rollback_response = tool.validate_rollback_response(
            client.request("/api/v1/update/rollback", {}),
            source_version=args.target_version,
            target_version=source_version,
        )
        tool.wait_until(
            lambda: client.request("/api/v1/update/status").get("current_version")
            == source_version,
            args.update_timeout,
            f"rollback to v{source_version}",
        )
        tool.wait_for_image_health(client, args.update_timeout, f"v{source_version} rollback readiness")
        client.login()
        rollback_job = tool.wait_for_successful_job(
            client,
            job_id=rollback_response["job_id"],
            timeout=args.update_timeout,
            description=f"rollback to v{source_version}",
        )
        rollback_status = selected_status(
            app, client, version=source_version, descriptor=source_descriptor,
            inventory=source_inventory, completed_job=None,
        )
        reapply_job = tool.apply_once_and_wait(
            client,
            "/api/v1/update/retry",
            version=args.target_version,
            job_id=secrets.token_hex(16),
            timeout=args.update_timeout,
        )
        tool.wait_for_image_health(client, args.update_timeout, "candidate reapply")
        reapply_status = selected_status(
            app, client, version=args.target_version, descriptor=target_descriptor,
            inventory=target_inventory, completed_job=reapply_job,
        )

        after_identity = identity(
            app, image_id=image_id, manifest_digest=manifest_digest
        )
        after_inventory = tool.image_inventory(app)
        tool.validate_image_inventory(before_inventory, after_inventory)
        tool.validate_preservation(before_hashes, tool.persistent_hashes(app))
        if before_identity != after_identity:
            raise tool.CapabilityError("Container or image identity changed.")
        receipt.update({
            "status": "passed",
            "source_check": source_check,
            "source_apply": source_apply,
            "source_restart": source_restart,
            "target_check": target_check,
            "target_apply": target_apply,
            "target_restart": target_restart,
            "rollback_status": rollback_status,
            "reapply_status": reapply_status,
            "identity": {"before": before_identity, "after": after_identity},
            "image_inventory_sha256": before_inventory["sha256"],
            "checks": {
                "signed_source": True,
                "signed_target": True,
                "source_apply_restart": True,
                "target_apply_restart": True,
                f"rollback_to_{source_version}": True,
                "reapply": True,
                "same_container": True,
                "same_image": True,
                "image_packages_unchanged": True,
                "persistent_state": True,
            },
        })
    except Exception as exc:
        receipt["status"] = "failed"
        receipt["failure"] = str(exc)[:1000]
    finally:
        logs = {}
        log_failures = []
        for name, container in (("app", app), ("feed", feed)):
            result = tool.run(["docker", "logs", container], check=False, timeout=30)
            path = args.evidence_json.parent / f"{args.evidence_json.stem}-{name}.log"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(result.stdout + result.stderr, encoding="utf-8")
            logs[name] = {
                "file": path.name,
                "sha256": sha256_file(path),
                "size": path.stat().st_size,
            }
            if result.returncode != 0 or path.stat().st_size == 0:
                log_failures.append(f"docker_logs:{name}")
        receipt["logs"] = logs
        cleanup_failures = resources.cleanup()
        shutil.rmtree(root, ignore_errors=True)
        receipt["cleanup"] = {
            "status": "passed" if not cleanup_failures else "failed",
            "failures": cleanup_failures,
        }
        if (cleanup_failures or log_failures) and receipt.get("status") == "passed":
            receipt["status"] = "failed"
            receipt["failure"] = (
                "Native Docker evidence retention failed: "
                + ", ".join(log_failures + cleanup_failures)
            )
    return receipt


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-version", choices=tuple(SOURCE_RELEASES), default=SOURCE_VERSION)
    parser.add_argument("--source-catalog", type=Path, required=True)
    parser.add_argument("--source-amd64-bundle", type=Path, required=True)
    parser.add_argument("--source-arm64-bundle", type=Path, required=True)
    parser.add_argument("--target-catalog", type=Path, required=True)
    parser.add_argument("--target-amd64-bundle", type=Path, required=True)
    parser.add_argument("--target-arm64-bundle", type=Path, required=True)
    parser.add_argument("--target-version", required=True)
    parser.add_argument("--target-commit", required=True)
    parser.add_argument("--image-repository", default="coderluii/channelwatch")
    parser.add_argument("--image-index-digest", required=True)
    parser.add_argument("--architecture", choices=("amd64", "arm64"), required=True)
    parser.add_argument("--evidence-json", type=Path, required=True)
    parser.add_argument("--startup-timeout", type=int, default=180)
    parser.add_argument("--update-timeout", type=int, default=900)
    args = parser.parse_args()
    args.target_version = args.target_version.strip().lstrip("v")
    if args.target_version not in TARGET_SOURCES or SHA40.fullmatch(args.target_commit) is None:
        raise SystemExit("This verifier is bounded to exact v1.6.1, v1.6.2, v1.6.3, v1.6.4, v1.6.5, v1.6.6, v1.6.7, v1.6.8, v1.6.9 and v1.7.0 candidates.")
    if args.source_version not in TARGET_SOURCES[args.target_version]:
        raise SystemExit("This candidate requires an exact immutable predecessor source.")
    args.evidence_json.parent.mkdir(parents=True, exist_ok=True)
    receipt = qualify(args)
    args.evidence_json.write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(receipt, sort_keys=True))
    return 0 if receipt.get("status") == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
