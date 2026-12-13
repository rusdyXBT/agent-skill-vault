<!-- Copied into Agent Skill Vault. Source: bundle Dossier (no original link recorded) | License: unknown unless stated in the skill itself. -->

# Verify On-Chain Amounts Before Quoting Them

## Convert raw units to human units

- Read the token decimals from the token contract before you convert any raw balance.

- Divide the raw balance by 10 raised to the decimals value and quote only the result.

- Cross-check the converted balance against a second independent reading such as a wallet display or a fresh on-chain call before you report it.

- Stop and recheck when the two readings disagree and do not publish the larger figure while they disagree.

## Verify the chain and currency of a price or floor

- Confirm the chain of the collection or token contract before you attach a currency label to its floor price.

- Read the marketplace currency field directly instead of trusting a page selector label or a previous quote.

- Correct the earlier quote in the same thread when a currency label proves wrong and restate the total that depended on it.

## Check pool depth before quoting a sell value

- Read both sides of the pool reserves before you turn a spot price into a sell estimate.

- Treat the pool token stock as inventory, not as the amount you can sell at the spot price.

- Cap any sell estimate by the pool depth after fees and slippage and say plainly when the depth cannot absorb the proposed sale.

- Treat a listing floor as an asking price, not as a realized sale, until a sale at that price is verified.

## Derive a gas fee from live inputs, never model it

- Read the live gas price from the chain RPC before you quote any gas fee.

- Take the gas used from a live simulation or from a recent real transaction for the same call and never invent a gas figure.

- Multiply gas price by gas used and show that multiplication beside the quoted fee so the arithmetic can be checked.

- Add the layer one fee from the same live source on a rollup chain and name it separately instead of folding it into the gas price.

- Quote a range when the layer one fee varies and recheck the live sample at the firing window instead of issuing a new single number on every recheck.

- Label a fee unverified when no live simulation or recent real transaction exists and name the check that would verify it.

## Present only verified amounts

- Quote amounts in human units with the token symbol and the contract chain beside them.

- Leave an unverified floor or price at zero in a total and name the gap instead of filling it with a paper value.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Quote a range when liquidity is thin instead of a single point estimate.

- Wait for a second pool or sale before upgrading a paper value to a cash value.
