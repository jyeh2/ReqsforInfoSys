// Packer — FR-015, FR-016, FR-017 · A4-CR-4 (QR-1): large tap targets, non-color ticked cue, swap marker
import { itemById } from '../domain/plan';
import { phaseAt } from '../domain/schedule';
import { allLinesChecked, isBoxChecked, packingList } from '../domain/packing';
import { useStore } from '../state/store';

export function PackingView() {
  const { state, dispatch } = useStore();
  const item = (id: string) => itemById(state.items, id);
  const packing = phaseAt(state.clock, state.schedule) === 'packing';

  if (state.plan.status !== 'confirmed') {
    return (
      <section>
        <h2>Packing lists</h2>
        <p className="notice">Packing lists are available after the box is confirmed.</p>
      </section>
    );
  }

  return (
    <section>
      <h2>Packing lists</h2>
      {packing && <p className="notice">Lists locked — packing has started, no further changes.</p>}
      <div className="cards pack-cards">
        {state.members.map((m) => {
          const list = packingList(state, m.id)!;
          const checked = new Set(state.packingChecks[m.id] ?? []);
          const done = isBoxChecked(state, m.id);
          return (
            <div key={m.id} className={`card ${done ? 'card-done' : ''}`}>
              <div className="section-head">
                <h3>{m.name}</h3>
                {done && <span className="badge status-confirmed">Checked</span>}
              </div>
              <ul className="pack-list">
                {list.map((l) => {
                  const ticked = checked.has(l.itemId);
                  const it = item(l.itemId);
                  return (
                    <li key={l.itemId}>
                      {/* CR-4 / QR-1: the whole line is the tap target; ticked state shown by text + strike-through, not color. */}
                      <label className={`pack-line ${ticked ? 'ticked' : ''}`}>
                        <input type="checkbox" checked={ticked} onChange={() => dispatch({ type: 'toggleCheck', memberId: m.id, itemId: l.itemId })} />
                        <span className="pack-text">
                          {l.swappedFrom && <><span className="swap-marker">Swap</span>{' '}</>}
                          <span className="item-name">{l.qty} {it.unit} {it.name}</span>
                          {l.swappedFrom && <span className="swap-note"> (replaces {item(l.swappedFrom).name})</span>}
                        </span>
                        <span className="pack-status" aria-hidden="true">{ticked ? '\u2713 Packed' : 'To pack'}</span>
                      </label>
                    </li>
                  );
                })}
              </ul>
              <button
                className="box-button"
                disabled={!allLinesChecked(state, m.id) && !state.packingMarked[m.id]}
                onClick={() => dispatch({ type: 'markChecked', memberId: m.id, value: !state.packingMarked[m.id] })}
              >
                {state.packingMarked[m.id] ? 'Unmark box' : 'Mark box checked'}
              </button>
            </div>
          );
        })}
      </div>
    </section>
  );
}
