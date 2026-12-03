// Packer — FR-015, FR-016, FR-017; FR-025 [CR-4]: readable and usable with gloves and without color.
import { itemById } from '../domain/plan';
import { phaseAt } from '../domain/schedule';
import { formatQty } from '../domain/memberBox';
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
                  const isTicked = checked.has(l.itemId);
                  const name = item(l.itemId).name;
                  return (
                    <li key={l.itemId}>
                      {/* FR-025a: the whole line is the tap target; FR-025b: "Packed" + strike-through, not color */}
                      <label className={`pack-line ${isTicked ? 'is-packed' : ''} ${l.swappedFrom ? 'is-swap' : ''}`}>
                        <input
                          type="checkbox"
                          checked={isTicked}
                          onChange={() => dispatch({ type: 'toggleCheck', memberId: m.id, itemId: l.itemId })}
                        />
                        <span className="pack-text">
                          <span className="pack-main">
                            {/* FR-025d: swap marker before the item, at least item size */}
                            {l.swappedFrom && <span className="swap-marker">Swap</span>}
                            <span className="pack-item">
                              {l.qty} {item(l.itemId).unit} {name}
                            </span>
                          </span>
                          {l.swappedFrom && (
                            <span className="pack-replaces">
                              replaces {formatQty({ itemId: l.swappedFrom, qty: l.qty }, state.items)}
                            </span>
                          )}
                        </span>
                        <span className="pack-status">{isTicked ? 'Packed' : 'To pack'}</span>
                      </label>
                    </li>
                  );
                })}
              </ul>
              <button
                className="pack-box-button"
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
